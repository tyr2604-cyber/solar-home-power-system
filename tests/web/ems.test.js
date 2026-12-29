import assert from "node:assert/strict";
import { readFileSync } from "node:fs";
import { test } from "node:test";
import { battery, dischargeLimitW, NOMINAL_V, planCharge, pvPowerW, runtimeHours, simulate, smallestBattery } from "../../docs/assets/js/ems.js";

const golden = JSON.parse(readFileSync(new URL("./ems-golden.json", import.meta.url)));
const bat = battery((200 * NOMINAL_V) / 1000);
const close = (a, b, tolerance = 1e-6) => assert.ok(Math.abs(a - b) <= tolerance, `${a} ≈ ${b}`);

test("runtime matches Python", () => golden.runtime.forEach((g) => close(runtimeHours(bat, g.soc, g.load), g.hours)));
test("charge plan matches Python", () => golden.plan.forEach((g) => {
  const p = planCharge(bat, g.soc, g.window);
  assert.deepEqual([p.mode, p.target, p.cooling], [g.mode, g.target, g.cooling]);
  close(p.currentA, g.currentA, 0.051); // Python rounds to 0.1 A
}));
test("discharge limit matches Python", () => golden.limit.forEach((g) => close(dischargeLimitW(bat, g.soc), g.watts)));
test("solar curve matches Python", () => golden.pv.forEach((g) => close(pvPowerW(g.hour, 1800), g.watts)));
test("smallest battery really survives, half a step less does not", () => {
  const input = { loadW: 400, onH: 2, offH: 10, pvW: 0 };
  const kwh = smallestBattery(input);
  assert.equal(simulate({ ...input, kwh }).emptyAt, null);
  assert.notEqual(simulate({ ...input, kwh: kwh - 0.5 }).emptyAt, null);
});
