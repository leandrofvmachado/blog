// Runs search.js without a browser. Usage: node search.mjs "query 1" "query 2" ...
// Same output: query | title | channel | subs | views | age.
import { readFileSync } from "node:fs";

const queries = process.argv.slice(2);
if (!queries.length) { console.error('usage: node search.mjs "query" ...'); process.exit(1); }
const src = readFileSync(new URL("./search.js", import.meta.url), "utf8")
  .replace(/const QUERIES = \[.*?\];/, () => `const QUERIES = ${JSON.stringify(queries)};`);
const realFetch = globalThis.fetch;
globalThis.fetch = (path) => realFetch("https://www.youtube.com" + path, { headers: { "accept-language": "pt-BR" } });
console.log(await (0, eval)(src)());
