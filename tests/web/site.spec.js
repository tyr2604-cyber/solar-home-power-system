import { test, expect } from "@playwright/test";

const PROFILE = "https://github.com/tyr2604-cyber";
const REPO = `${PROFILE}/solar-home-power-system`;

function watch(page) {
  const problems = [];
  page.on("pageerror", (e) => problems.push(`pageerror: ${e.message}`));
  page.on("console", (m) => { if (["error", "warning"].includes(m.type())) problems.push(`console: ${m.text()}`); });
  page.on("response", (r) => { if (r.status() >= 400) problems.push(`${r.status()}: ${r.url()}`); });
  return problems;
}

/** Scrolls through the whole page so that lazy parts load. */
async function walk(page) {
  await page.evaluate(async () => {
    for (let y = 0; y < document.documentElement.scrollHeight; y += innerHeight * 0.8) {
      scrollTo({ top: y, behavior: "instant" });
      await new Promise((r) => setTimeout(r, 60));
    }
  });
}

for (const [path, title] of [["/", "Blackouts happen."], ["/de/", "Der Strom fällt aus."]]) {
  test(`${path} loads completely without errors or sideways scrolling`, async ({ page }) => {
    const problems = watch(page);
    await page.goto(path);
    await expect(page.locator("h1")).toContainText(title);
    await walk(page);
    await page.waitForLoadState("networkidle");
    expect(await page.evaluate(() => document.documentElement.scrollWidth - document.documentElement.clientWidth)).toBe(0);
    expect(problems).toEqual([]);
  });
}

test("text stays inside the screen from 320 px up", async ({ page }) => {
  for (const width of [320, 390, 768, 1024, 1920]) {
    await page.setViewportSize({ width, height: 740 });
    for (const path of ["/", "/de/"]) {
      await page.goto(path);
      const outside = await page.evaluate(() => [...document.querySelectorAll("h1,h2,h3,p,li,dt,dd,a,button,label,output")]
        .filter((el) => { const r = el.getBoundingClientRect(); return r.width > 0 && (r.right > innerWidth + 1 || r.left < -1) && !el.closest(".skip"); })
        .map((el) => el.textContent.trim().slice(0, 40)));
      expect(outside, `${path} at ${width} px`).toEqual([]);
    }
  }
});

test("the breaker cuts the grid and restores it", async ({ page }) => {
  await page.goto("/");
  const breaker = page.locator("#breaker");
  await breaker.click();
  await expect(page.locator(".hero")).toHaveClass(/is-off/);
  await expect(page.locator("#hero-status")).toContainText("never noticed");
  await expect(breaker).toHaveText("Restore the grid");
  await breaker.click();
  await expect(page.locator(".hero")).not.toHaveClass(/is-off/);
});

test("the battery opens while scrolling", async ({ page }) => {
  await page.goto("/");
  await page.evaluate(() => { const s = document.querySelector(".inside"); scrollTo({ top: s.offsetTop + (s.offsetHeight - innerHeight) * 0.95, behavior: "instant" }); });
  await expect(page.locator(".inside")).toHaveClass(/is-live/);
  await expect(page.locator('.inside li[data-layer="cooling"]')).toHaveClass("is-on");
});

test("the planner answers, warns and shares its state", async ({ page }) => {
  await page.goto("/?load=1500&size=2&on=1&off=24&pv=0#planner");
  await expect(page.locator("#verdict")).toContainText("empty after");
  await expect(page.locator("#o-runtime")).toHaveText("1.1 h");
  await page.locator("#size").fill("30");
  await page.locator("#load").fill("100");
  await expect(page.locator("#verdict")).toContainText("never runs empty");
  await page.locator("#share").click();
  await expect(page).toHaveURL(/load=100&size=30/);
});

test("a photo opens large and closes with Escape", async ({ page }) => {
  await page.goto("/");
  await page.locator(".photo button").first().click();
  await expect(page.locator("#lightbox")).toBeVisible();
  await page.keyboard.press("Escape");
  await expect(page.locator("#lightbox")).toBeHidden();
});

test("the film starts from the poster", async ({ page }) => {
  await page.goto("/");
  await page.locator("#film-play").click();
  await expect(page.locator("#film-play")).toHaveCount(0);
  await page.waitForFunction(() => document.getElementById("film-video").readyState >= 2);
});

test("every image size exists", async ({ page, request }) => {
  await page.goto("/");
  const urls = await page.evaluate(() => {
    const found = new Set();
    for (const el of document.querySelectorAll("[srcset],[src],[imagesrcset],[data-src],[data-full]"))
      for (const name of ["srcset", "src", "imagesrcset", "data-src", "data-full"])
        for (const part of (el.getAttribute(name) ?? "").split(", ")) {
          const url = part.trim().split(" ")[0];
          if (url && !url.startsWith("data:")) found.add(new URL(url, location.href).href);
        }
    return [...found];
  });
  expect(urls.length).toBeGreaterThan(40);
  for (const url of urls) expect((await request.head(url)).status(), url).toBe(200);
});

test("without JavaScript or motion everything is readable", async ({ browser }) => {
  for (const options of [{ javaScriptEnabled: false }, { reducedMotion: "reduce" }]) {
    const context = await browser.newContext(options);
    const page = await context.newPage();
    await page.goto("/");
    for (const li of await page.locator(".inside li").all()) await expect(li).toBeVisible();
    await expect(page.locator(".inside__still")).toBeVisible();
    await context.close();
  }
});

test("old German links still work, renders are labelled, the creator is credited", async ({ page }) => {
  await page.goto("/?lang=de");
  await expect(page).toHaveURL(/\/de\/$/);
  await page.goto("/");
  await expect(page.locator(".hero__by")).toHaveText("Created by tyr2604-cyber");
  await expect(page.locator("#creator h2")).toContainText("tyr2604-cyber");
  for (const place of [".hero", ".inside", "#bms", "#pouch"]) await expect(page.locator(place)).toContainText("3D render");
  const links = await page.locator('a[href*="github.com"]').evaluateAll((all) => all.map((a) => a.href));
  for (const href of links) expect(href === PROFILE || href.startsWith(REPO), href).toBe(true);
});
