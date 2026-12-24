// Reads YouTube Studio metrics the Analytics API does not expose, through the
// user's own logged-in Chrome (remote debugging on: chrome://inspect/#remote-debugging).
// Chrome asks "Allow remote debugging?" on each connection; we wait up to 5 min for the click.
// stdin:  {"channel": "UC...", "videos": {"<id>": "long" | "short" | null}}
// stdout: {"videos": {id: {...}}, "channel": {...}, "errors": [...]}
// Studio text is matched in Portuguese (pt-BR UI).
import { chromium } from "playwright-core";
import { readFileSync } from "node:fs";
import { homedir } from "node:os";

const input = JSON.parse(readFileSync(0, "utf8"));
const STUDIO = "https://studio.youtube.com";
const errors = [];

// "1.340" -> 1340, "3,7%" -> 3.7, "3,3 mil" -> 3300, "—" -> null
const num = (s) => {
  if (!s || !/\d/.test(s)) return null;
  const mil = /mil/.test(s);
  const n = parseFloat(s.replace(/[%\s]|mil/g, "").replace(/\./g, "").replace(",", "."));
  return mil ? n * 1000 : n;
};

// label/percent pairs listed right after a heading, e.g. traffic sources.
// The heading text can also appear hidden (tooltips), so try every copy.
const pairs = (text, heading) => {
  const lines = text.split("\n").map((l) => l.trim());
  for (let start = 0; start < lines.length; start++) {
    if (!lines[start].startsWith(heading)) continue;
    const out = {};
    for (let i = start + 1; i < Math.min(start + 40, lines.length - 1); i++) {
      if (/^[\d,]+%$/.test(lines[i + 1]) && !/^[\d,]+%$/.test(lines[i])) {
        out[lines[i]] = num(lines[i + 1]);
        i++;
      } else if (Object.keys(out).length || i > start + 6) break;
    }
    if (Object.keys(out).length) return out;
  }
  return null;
};

const [port, path] = readFileSync(`${homedir()}/.config/google-chrome/DevToolsActivePort`, "utf8").split("\n");
const browser = await chromium.connectOverCDP(`ws://127.0.0.1:${port}${path}`, { timeout: 300000 });
let page = await browser.contexts()[0].newPage();

async function read(url, ready, label) {
  for (let attempt = 1; ; attempt++) {
    try {
      await page.goto(url);
      await page.waitForFunction((re) => new RegExp(re).test(document.body.innerText), ready.source, { timeout: 40000 });
      await page.waitForTimeout(800);
      return await page.innerText("body");
    } catch (e) {
      // a crashed tab never recovers: open a new one, or every later read fails too
      if (/crashed|closed/i.test(e.message)) {
        await page.close().catch(() => {});
        page = await browser.contexts()[0].newPage();
      }
      if (attempt < 2) continue;
      errors.push(`${label}: ${e.message.split("\n")[0]}`);
      return null;
    }
  }
}

const videos = {};
const result = { videos, channel: {}, errors };
try {
  await page.goto(`${STUDIO}/channel/${input.channel}`);
  if (page.url().includes("accounts.google.com")) {
    throw new Error("Chrome is not logged in to YouTube Studio.");
  }
  // 1. impressions + CTR for every video, since published
  const ch = input.channel;
  const explore = `${STUDIO}/channel/${ch}/analytics/tab-overview/period-default/explore?entity_type=CHANNEL&entity_id=${ch}`
    + "&time_period=lifetime&explore_type=TABLE_AND_CHART&chart_type=LINE_CHART&metric=VIEWS&granularity=DAY"
    + "&t_metrics=VIEWS&t_metrics=VIDEO_THUMBNAIL_IMPRESSIONS&t_metrics=VIDEO_THUMBNAIL_IMPRESSIONS_VTR"
    + "&dimension=VIDEO&o_column=VIEWS&o_direction=ANALYTICS_ORDER_DIRECTION_DESC";
  if (await read(explore, /Impressões de miniaturas/, "explore table")) {
    const rows = await page.$$eval("yta-explore-table-row, [role=row]", (rs) => rs.map((r) => {
      const a = r.querySelector('a[href*="/video/"]');
      const img = r.querySelector('img[src*="/vi"]');
      const id = (a && a.href.match(/video\/([\w-]{11})/) || [])[1] || (img && img.src.match(/vi(?:_webp)?\/([\w-]{11})/) || [])[1];
      return [id, r.innerText.split("\n").map((s) => s.trim()).filter(Boolean)];
    }));
    for (const [id, cells] of rows) {
      // cells end with: views, % of total, impressions, CTR
      if (!id || cells.length < 5 || !(id in input.videos)) continue;
      const [views, , impr, ctr] = cells.slice(-4);
      videos[id] = { views: num(views), impressions: num(impr), ctr: num(ctr) };
    }
  }

  // 2. per video: Shorts stayed/swiped, long-form new/casual/regular viewers
  for (const [id, fmt] of Object.entries(input.videos)) {
    const v = (videos[id] ??= {});
    if (fmt === "short") {
      const t = await read(`${STUDIO}/video/${id}/analytics/tab-overview/period-lifetime`, /Continuaram assistindo|Engajamento dos espectadores[\s\S]{0,80}Não há dados/, `short ${id}`);
      const m = t && t.match(/([\d,]+%)\nContinuaram assistindo\n([\d,]+%)\nIgnorado/);
      if (m) Object.assign(v, { stayed: num(m[1]), swiped: num(m[2]) });
    } else if (fmt === "long") {
      const t = await read(`${STUDIO}/video/${id}/analytics/tab-build_audience/period-lifetime`, /Público por comportamento de visualização[\s\S]{0,80}(Novos espectadores\n[\d,]+%|Não há dados)/, `audience ${id}`);
      const p = t && pairs(t, "Público por comportamento de visualização");
      if (p && p["Novos espectadores"] != null) {
        Object.assign(v, { new_pct: p["Novos espectadores"], returning_pct: (p["Espectadores casuais"] ?? 0) + (p["Espectadores frequentes"] ?? 0) });
      }
    }
  }

  // 3. channel, last 28 days
  const c = result.channel;
  const aud = await read(`${STUDIO}/channel/${ch}/analytics/tab-build_audience/period-default`, /Público por comportamento de visualização[\s\S]{0,80}(Novos espectadores\n[\d,]+%|Não há dados)/, "channel audience");
  if (aud) c.viewers = pairs(aud, "Público por comportamento de visualização");
  // true weekly count: unique and returning viewers over Studio's "last 7 days".
  // Loading these metrics straight from the URL gives Studio's error page in a
  // fresh tab, so open a plain views table and add them through the metric picker.
  const weekUrl = `${STUDIO}/channel/${ch}/analytics/tab-overview/period-default/explore?entity_type=CHANNEL&entity_id=${ch}`
    + "&time_period=week&explore_type=TABLE_AND_CHART&chart_type=LINE_CHART&metric=EXTERNAL_VIEWS&granularity=DAY"
    + "&t_metrics=EXTERNAL_VIEWS&t_metrics=EXTERNAL_WATCH_TIME&dimension=CREATOR_CONTENT_TYPE&o_column=EXTERNAL_VIEWS&o_direction=ANALYTICS_ORDER_DIRECTION_DESC";
  if (await read(weekUrl, /Tipo de conteúdo[\s\S]*Total\n/, "weekly viewers")) {
    try {
      const wk = await page.evaluate(async () => {
        const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
        const pg = document.querySelector("yta-explore-page");
        [...pg.querySelectorAll("*")].find((e) => e.getAttribute?.("aria-label") === "Adicionar métrica à tabela").click();
        await sleep(2500);
        for (const w of ["Espectadores únicos", "Espectadores recorrentes"]) {
          const cb = [...document.querySelectorAll("ytcp-checkbox-lit")]
            .find((e) => (e.getAttribute("aria-label") || e.innerText).trim() === w && e.getClientRects().length);
          cb.scrollIntoView();
          (cb.querySelector("[role=checkbox]") || cb).click();
        }
        await sleep(800);
        [...document.querySelectorAll("ytcp-button,button")].find((e) => e.innerText.trim() === "Aplicar" && e.getClientRects().length).click();
        for (let i = 0; i < 20; i++) {
          await sleep(1000);
          const t = pg.innerText;
          if (/Espectadores recorrentes[\s\S]*Total\n/.test(t)) return t;
        }
        return null;
      });
      // header names sit between "Tipo de conteúdo" and "Total"; the Total row has one value per header
      const lines = (wk || "").split("\n").map((l) => l.trim());
      const ti = lines.lastIndexOf("Total");
      const hi = lines.lastIndexOf("Tipo de conteúdo", ti);
      const total = ti > 0 && hi >= 0 ? Object.fromEntries(lines.slice(hi + 1, ti).map((h, i) => [h, lines[ti + 1 + i]])) : null;
      if (total && "Espectadores recorrentes" in total) {
        Object.assign(c, { week_unique: num(total["Espectadores únicos"]), week_returning: num(total["Espectadores recorrentes"]) ?? 0,
                           week_watch_hours: num(total["Tempo de exibição (horas)"]) });
      } else errors.push("weekly viewers: table not found");
    } catch (e) {
      errors.push(`weekly viewers: ${e.message.split("\n")[0]}`);
    }
  }
  const content = await read(`${STUDIO}/channel/${ch}/analytics/tab-content/period-default`, /Taxa de cliques na miniatura/, "channel content");
  if (content) {
    const m = content.match(/Como as impressões levam ao tempo de exibição[\s\S]*?Impressões de miniatura\n([^\n]+)\nTaxa de cliques na miniatura\n([^\n]+)/);
    if (m) Object.assign(c, { impressions: num(m[1]), ctr: num(m[2]) });
    for (const [chip, key, heading] of [["Vídeos", "long_traffic", "Como os espectadores acham seus vídeos"], ["Shorts", "shorts_traffic", "Como os espectadores acham seus Shorts"]]) {
      await page.getByRole("tab", { name: chip, exact: true }).or(page.getByText(chip, { exact: true })).first().click();
      await page.waitForFunction((h) => document.body.innerText.includes(h), heading, { timeout: 15000 }).catch(() => errors.push(`chip ${chip}`));
      await page.waitForTimeout(1500);
      const t = await page.innerText("body");
      c[key] = pairs(t, heading);
      if (chip === "Shorts") {
        const s = t.match(/([\d,]+%)\nContinuaram assistindo/);
        c.shorts_stayed = s ? num(s[1]) : null;
      }
    }
  }
} finally {
  await page.close();
}
// exit without browser.close(): on a CDP connection that could close the user's Chrome
process.stdout.write(JSON.stringify(result), () => process.exit(0));
