/**
 * Renders docs/index.html (English) and docs/de/index.html (German) from one template.
 *   node site/build.mjs           write the pages
 *   node site/build.mjs --check   fail if the committed pages are out of date (used in CI)
 */
import { mkdirSync, readFileSync, writeFileSync } from "node:fs";
import en from "./locales/en.mjs";
import de from "./locales/de.mjs";
import { page } from "./page.mjs";

const read = (p) => readFileSync(new URL(p, import.meta.url), "utf8");

/** Both languages need the same keys and list lengths. */
function shape(value) {
  if (Array.isArray(value)) return value.map(shape);
  if (value && typeof value === "object") return Object.fromEntries(Object.entries(value).map(([k, v]) => [k, shape(v)]));
  return "";
}
if (JSON.stringify(shape(en)) !== JSON.stringify(shape(de))) throw new Error("en.mjs and de.mjs have different keys");

const css = read("./styles.css").replace(/\/\*[\s\S]*?\*\//g, "").replace(/\s*\n\s*/g, "").replace(/\s*([{};,>])\s*/g, "$1").replace(/:\s+/g, ":").replace(/;}/g, "}");
const images = JSON.parse(read("./images.json"));
const hero = JSON.parse(read("./hero.json"));
const planOutput = read("./plan-output.txt").trim();

const check = process.argv.includes("--check");
for (const [t, path] of [[en, "../docs/index.html"], [de, "../docs/de/index.html"]]) {
  const html = page(t, { images, hero, css, languages: ["en", "de"] }).replace("{{plan-output}}", planOutput.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;"));
  const file = new URL(path, import.meta.url);
  if (check) {
    if (readFileSync(file, "utf8") !== html) { console.error(`${path} is out of date: run "npm run build"`); process.exitCode = 1; }
  } else {
    mkdirSync(new URL(".", file), { recursive: true });
    writeFileSync(file, html);
    console.log(`${path} ${(html.length / 1024).toFixed(0)} KB`);
  }
}
