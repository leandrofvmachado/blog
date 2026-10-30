# Browser snippets (Chrome MCP)

Used by `audience-pulse`. Run with `evaluate_script` on the skill's own tab.
YouTube changes its markup often; if a snippet returns nothing, inspect the DOM before assuming
there is no data. Every `sleep` below is random on purpose: fixed intervals look like a bot.

## List a channel's recent videos

Open `<canal>/videos`, wait ~3 s, then:

```js
() => [...document.querySelectorAll('ytd-rich-item-renderer')].slice(0, 20).map(e => {
  const a = e.querySelector('a[href^="/watch"]');
  const lines = e.innerText.split('\n').map(s => s.trim()).filter(Boolean);
  return { id: a && new URL(a.href).searchParams.get('v'), info: lines.join(' | ') };
}).filter(v => v.id)
```

`info` has duration, title, views and the relative date ("há 3 dias", "2 weeks ago"). Keep videos
within the window (7 days = up to "há 6 dias"/"6 days ago"; "1 week ago" is out). Shorts and
live replays are fine, but note them.

## Playlist "AI"

Open `youtube.com/feed/playlists`, find the playlist titled `AI`, open it. Then:

```js
() => [...document.querySelectorAll('ytd-playlist-video-renderer')].map(e => {
  const a = e.querySelector('a#video-title');
  return { id: a && new URL(a.href).searchParams.get('v'), title: a?.innerText.trim(),
           channel: e.querySelector('ytd-channel-name')?.innerText.trim() };
}).filter(v => v.id)
```

If the list is long, scroll with random pauses until it stops growing (max 10 scrolls).

## Read up to 100 comments

On the watch page (default sort, "Mais relevantes" / "Top comments"):

```js
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const rand = (a, b) => a + Math.random() * (b - a);
  const count = () => document.querySelectorAll('ytd-comment-thread-renderer').length;
  await sleep(rand(2500, 4500));
  // fresh page: comments only start loading once their section scrolls into view
  if (count() === 0) {
    document.querySelector('ytd-comments')?.scrollIntoView();
    await sleep(rand(3000, 5000));
  }
  let still = 0;
  for (let i = 0; i < 25 && count() < 100 && still < 4; i++) {
    const before = count();
    // bring the LAST loaded comment to the bottom of the viewport: the "load more" trigger sits
    // right below it (20 per batch). Scrolling to the end of the page overshoots it.
    const threads = document.querySelectorAll('ytd-comment-thread-renderer');
    threads[threads.length - 1]?.scrollIntoView({ block: 'end' });
    window.scrollBy(0, rand(100, 300));
    await sleep(rand(2000, 4500));
    still = count() === before ? still + 1 : 0;
  }
  const total = document.querySelector('ytd-comments-header-renderer #count')?.innerText;
  const comments = [...document.querySelectorAll('ytd-comment-thread-renderer')].slice(0, 100).map(t => ({
    likes: t.querySelector('#vote-count-middle')?.innerText.trim() || '0',
    // the badge elements exist (empty) on every comment; only a real badge has content
    creator: !!t.querySelector('#author-comment-badge')?.innerHTML.trim(),
    pinned: !!t.querySelector('#pinned-comment-badge')?.innerHTML.trim(),
    text: t.querySelector('#content-text')?.innerText.slice(0, 600),
  }));
  return { total, n: comments.length, comments };
}
```

Pass `filePath` to `evaluate_script` to save the result straight into the run's data folder
instead of printing 100 comments into the conversation.

## Reddit top posts (Reddit variant)

Run on a tab already open on `https://www.reddit.com/r/<sub>/` (same origin, so the author's
login is used). `t=week` is the last 7 days.

```js
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  const sub = location.pathname.split('/')[2];
  await sleep(1500 + Math.random() * 2500);
  const r = await fetch(`/r/${sub}/top.json?t=week&limit=100&raw_json=1`, { credentials: 'include' });
  if (!r.ok) return { err: r.status };
  const now = Date.now() / 1000;
  const posts = (await r.json()).data.children.map(c => c.data)
    .filter(p => !p.stickied && !p.distinguished)
    .map(p => ({ id: p.id, sub: p.subreddit, title: p.title, author: p.author, score: p.score,
      num_comments: p.num_comments, age_days: +((now - p.created_utc) / 86400).toFixed(1),
      flair: p.link_flair_text, is_self: p.is_self, url: p.is_self ? null : p.url,
      selftext: (p.selftext || '').slice(0, 3000), permalink: 'https://www.reddit.com' + p.permalink }));
  return { sub, posts };
}
```

Filter humor/news by `flair` and title, then take the first N or all above the score floor (from `fontes-reddit.md`). If the result is `{err: 403|429}`
or the page shows "Prove your humanity", stop; do not retry.

## Reddit top comments (Reddit variant)

Top-level comments only (`depth=1`), sorted by top. Replies are not read on purpose. Open the post's
permalink in the same tab first (navigate, then wait a few seconds), then:

```js
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  await sleep(2000 + Math.random() * 3000);
  const id = location.pathname.split('/')[4];
  const sub = location.pathname.split('/')[2];
  const r = await fetch(`/r/${sub}/comments/${id}.json?sort=top&depth=1&limit=100&raw_json=1`, { credentials: 'include' });
  if (!r.ok) return { err: r.status };
  const j = await r.json();
  const comments = j[1].data.children.filter(c => c.kind === 't1').map(c => c.data)
    .filter(c => c.author !== 'AutoModerator' && c.body && c.body !== '[deleted]' && c.body !== '[removed]')
    .slice(0, 100).map(c => ({ score: c.score, author: c.author, op: c.is_submitter,
      stickied: c.stickied, text: c.body.slice(0, 600) }));
  return { id, total: j[0].data.children[0].data.num_comments, n: comments.length, comments };
}
```

`total` includes replies, so "lidos/total" will look low; say so in the report. Save with
`filePath` instead of printing 100 comments. Wait with `sleep $((20 + RANDOM % 40))` in the shell
before the next post.

## Transcript fallback (only if yt-dlp fails)

```js
async () => {
  const sleep = ms => new Promise(r => setTimeout(r, ms));
  await sleep(2500);
  document.querySelector('#description-inline-expander #expand')?.click();
  await sleep(1500);
  const btn = [...document.querySelectorAll('button')]
    .find(b => /transcri/i.test((b.innerText || '') + (b.getAttribute('aria-label') || '')));
  if (!btn) return { err: 'no transcript button' };
  btn.click();
  await sleep(3500);
  return [...document.querySelectorAll('ytd-transcript-segment-renderer .segment-text')]
    .map(e => e.innerText.trim()).join(' ');
}
```

Tested: returned ~5,300 words for a 10-minute video.
