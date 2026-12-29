/**
 * Films film.html frame by frame.
 *   node tools/video/film/capture.mjs stills [scene …]   three frames per scene into BUILD/stills
 *   node tools/video/film/capture.mjs full   [scene …]   BUILD/scenes/<scene>.mp4
 *   node tools/video/film/capture.mjs poster             BUILD/stills/poster.png
 */
import { spawn } from "node:child_process";
import { createReadStream, existsSync, mkdirSync, renameSync } from "node:fs";
import { createServer } from "node:http";
import { extname, join, normalize } from "node:path";
import { fileURLToPath } from "node:url";
import { chromium } from "@playwright/test";

const ROOT = fileURLToPath(new URL("../../..", import.meta.url));
const BUILD = process.env.VIDEO_BUILD ?? join(ROOT, "build");
const TYPES = { ".html": "text/html", ".js": "text/javascript", ".json": "application/json", ".avif": "image/avif", ".jpg": "image/jpeg", ".png": "image/png", ".woff2": "font/woff2" };
const [mode = "stills", ...only] = process.argv.slice(2);

const server = createServer((request, response) => {
  const url = normalize(decodeURIComponent(request.url.split("?")[0]));
  const file = url.startsWith("/build/") ? join(BUILD, url.slice(7)) : join(ROOT, url);
  if (!existsSync(file)) { response.writeHead(404).end(); return; }
  response.writeHead(200, { "content-type": TYPES[extname(file)] ?? "application/octet-stream", "cache-control": "max-age=600" });
  createReadStream(file).pipe(response);
}).listen(0);

const browser = await chromium.launch({ executablePath: process.env.CHROME_PATH });
const page = await browser.newPage({ viewport: { width: 1920, height: 1080 } });
page.on("pageerror", (error) => { throw error; });
await page.goto(`http://localhost:${server.address().port}/tools/video/film/film.html`);
await page.waitForSelector("html[data-ready]", { state: "attached", timeout: 120_000 });
for (const dir of ["stills", "scenes"]) mkdirSync(join(BUILD, dir), { recursive: true });

const seek = (name, frame) => page.evaluate(([n, f]) => window.seek(n, f), [name, frame]);
const scenes = (await page.evaluate(() => window.scenes)).filter((s) => !only.length || only.includes(s.name));

if (mode === "poster") {
  await seek("title", 312);
  await page.evaluate(() => { 
    // room for the play button in the middle: headline above, creator below, no thumbnails
    document.getElementById("caption").style.visibility = "hidden";
    document.querySelectorAll("#scene > :not(#robot, h1)").forEach((el) => { el.style.visibility = "hidden"; });
    document.querySelector("#scene h1").style.top = "110px";
    Object.assign(document.querySelector("#scene p").style, { visibility: "visible", top: "770px" });
  });
  await page.screenshot({ path: join(BUILD, "stills", "poster.png") });
} else for (const { name, frames } of scenes) {
  if (mode === "stills") {
    for (const k of [0.3, 0.6, 0.93]) {
      const frame = Math.round(frames * k);
      await seek(name, frame);
      await page.screenshot({ path: join(BUILD, "stills", `${name}-${String(frame).padStart(4, "0")}.jpg`), type: "jpeg", quality: 90 });
    }
    continue;
  }
  const target = join(BUILD, "scenes", `${name}.mp4`), partial = target.replace(".mp4", ".part.mp4");
  const ffmpeg = spawn("ffmpeg", ["-v", "error", "-y", "-f", "image2pipe", "-c:v", "mjpeg", "-framerate", "30", "-i", "-", "-vf", "scale=out_range=tv,format=yuv420p", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-r", "30", partial], { stdio: ["pipe", "inherit", "inherit"] });
  const done = new Promise((resolve) => { ffmpeg.on("close", resolve); });
  for (let frame = 0; frame < frames; frame++) {
    await seek(name, frame);
    const shot = await page.screenshot({ type: "jpeg", quality: 92 });
    if (!ffmpeg.stdin.write(shot)) await new Promise((resolve) => { ffmpeg.stdin.once("drain", resolve); });
  }
  ffmpeg.stdin.end();
  if (await done) throw new Error(`ffmpeg failed on ${name}`);
  renameSync(partial, target);
  console.log(name, frames);
}
await browser.close();
server.close();
