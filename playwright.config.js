import { defineConfig, devices } from "@playwright/test";

export default defineConfig({
  testDir: "tests/web",
  testMatch: "*.spec.js",
  timeout: 30_000,
  retries: process.env.CI ? 1 : 0,
  use: {
    baseURL: "http://localhost:8765",
    trace: "retain-on-failure",
    // CI installs Playwright's Chromium; locally an existing Chrome can be used via CHROME_PATH
    launchOptions: process.env.CHROME_PATH ? { executablePath: process.env.CHROME_PATH } : {},
  },
  webServer: { command: "python3 -m http.server 8765 --directory docs", port: 8765, reuseExistingServer: true, stderr: "ignore" },
  projects: [
    { name: "desktop", use: { ...devices["Desktop Chrome"], viewport: { width: 1440, height: 900 } } },
    { name: "mobile", use: { ...devices["Pixel 7"] } },
  ],
});
