/** Renders the share image and the README banner from card.html:  node tools/cards/render.mjs */
import { fileURLToPath } from "node:url";
import { chromium } from "@playwright/test";

const here = new URL(".", import.meta.url);
const out = (name) => fileURLToPath(new URL(`../../docs/assets/img/${name}.jpg`, here));
const cards = [
  { kind: "og", width: 1200, height: 630 },      // link previews (LinkedIn, messengers)
  { kind: "banner", width: 1800, height: 720 },  // top of the README
];

const browser = await chromium.launch(process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {});
for (const { kind, width, height } of cards) {
  const page = await browser.newPage({ viewport: { width, height } });
  await page.goto(new URL(`card.html?kind=${kind}`, here).href);
  await page.evaluate(() => document.fonts.ready);
  await page.screenshot({ path: out(kind), type: "jpeg", quality: 88 });
  await page.close();
}
await browser.close();
