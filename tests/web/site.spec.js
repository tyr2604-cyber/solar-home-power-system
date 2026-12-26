import { test, expect } from "@playwright/test";

/** Collects console errors and failed requests so every test can assert a clean page. */
function watch(page) {
  const problems = [];
  page.on("pageerror", (e) => problems.push(`pageerror: ${e.message}`));
  page.on("console", (m) => { if (m.type() === "error") problems.push(`console: ${m.text()}`); });
  page.on("requestfailed", (r) => { if (!r.url().includes("github.com")) problems.push(`failed: ${r.url()}`); });
  return problems;
}

test("loads in English without errors and starts the scroll engine", async ({ page }) => {
  const problems = watch(page);
  await page.goto("/");
  await expect(page.locator("h1")).toContainText("Blackouts happen.");
  await expect(page.locator("html")).toHaveAttribute("lang", "en");
  await page.waitForFunction(() => Boolean(window.gsap && window.ScrollTrigger), null, { timeout: 10_000 });
  await expect(page.locator("#marquee span")).toHaveCount(12);
  await expect(page.locator("#risks .risk")).toHaveCount(6);
  expect(problems).toEqual([]);
});

test("language switch translates the page and is remembered", async ({ page }) => {
  await page.goto("/");
  await page.getByRole("button", { name: "DE", exact: true }).click();
  await expect(page.locator("h1")).toContainText("Der Strom fällt aus.");
  await expect(page).toHaveURL(/lang=de/);
  await page.reload();
  await expect(page.locator("html")).toHaveAttribute("lang", "de");
  await page.getByRole("button", { name: "EN", exact: true }).click();
  await expect(page.locator("h1")).toContainText("Blackouts happen.");
});

test("every image file referenced by the page exists (all sizes and formats)", async ({ page }) => {
  await page.goto("/");
  const urls = await page.evaluate(() => {
    const set = new Set();
    for (const img of document.querySelectorAll("img")) if (img.getAttribute("src")) set.add(new URL(img.getAttribute("src"), location.href).href);
    for (const el of document.querySelectorAll("[srcset], [imagesrcset]")) {
      const list = el.getAttribute("srcset") || el.getAttribute("imagesrcset");
      for (const part of list.split(",")) set.add(new URL(part.trim().split(/\s+/)[0], location.href).href);
    }
    set.add(new URL(document.querySelector("video").getAttribute("poster"), location.href).href);
    return [...set].filter((u) => !u.startsWith("data:"));
  });
  expect(urls.length).toBeGreaterThan(20);
  for (const url of urls) {
    const res = await page.request.get(url);
    expect(res.status(), url).toBe(200);
  }
});

test("accordion opens one row at a time", async ({ page }) => {
  await page.goto("/");
  const heads = page.locator(".row__head");
  await heads.nth(0).click();
  await expect(heads.nth(0)).toHaveAttribute("aria-expanded", "true");
  await heads.nth(1).click();
  await expect(heads.nth(0)).toHaveAttribute("aria-expanded", "false");
  await expect(heads.nth(1)).toHaveAttribute("aria-expanded", "true");
});

test("reduced motion: no animation engine, everything readable", async ({ browser }) => {
  const context = await browser.newContext({ reducedMotion: "reduce" });
  const page = await context.newPage();
  await page.goto("/");
  await page.waitForTimeout(1500);
  expect(await page.evaluate(() => Boolean(window.gsap))).toBe(false);
  await expect(page.locator("#power-title")).toBeVisible();
  await context.close();
});
