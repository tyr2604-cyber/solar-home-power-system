"""Studio stills on the page background: `bms` (MOSFET macro) and `pouch` (generation 2 pack).

python studio.py bms|pouch OUT.png HDRI [--width 1400] [--samples 128]
"""
import argparse
import math

import bpy
from pack import bms, materials
from parts import area_light, box, cable, camera, cylinder, empty, imperfect, material, render, reset, world
from room import text


def studio(hdri):
    world(hdri, 0.45, 2.2)
    area_light((-5, -6, 13), (0, 0, 0.5), 11, 1000)
    area_light((10, -3, 7), (0, 0, 1), 9, 260, (1, 0.9, 0.8))
    area_light((-3, 20, 8), (0, 0, 2), 38, 2500, (1, 0.99, 0.97), 17)


def bms_macro(m):
    board = bms(m, None)
    board.location = (0, 0, 0)
    ink = material("silk", "#dfe5df", 0.6)
    laser = material("laser", "#8b8d90", 0.6)
    for row in (-1, 1):
        for i in range(12):
            x = -0.94 + i * 0.171
            for k, line in enumerate(("N-CH", "MOSFET")):
                text(line, 0.02, laser, (x, row * 0.32 + 0.008 - k * 0.027, 0.1057), (0, 0, 0), align="CENTER")
            text(f"Q{i + 1 + (12 if row > 0 else 0)}", 0.03, ink, (x - 0.02, row * 0.485 - 0.012, 0.0085), (0, 0, 0))
    text("14S SMART BMS", 0.07, ink, (0.1, -0.14, 0.0085), (0, 0, 0))
    text("B-", 0.08, ink, (-1.22, -0.6, 0.0085), (0, 0, 0))
    mat = imperfect(material("esd-mat", "#6d7b85", 0.75), 8, (0.68, 0.84), 0.15, 140)
    box("mat", (30, 30, 0.1), mat, (0, 0, -0.062), 0)
    # one of the old parts and a coil of solder wire on the mat
    for x, y, a in ((-1.62, -1.02, 0.5), (-1.42, -1.16, 1.9)):
        g = empty("old", (x, y, -0.01))
        g.rotation_euler = (0, 0, a)
        box("fet", (0.1, 0.092, 0.045), m["chip"], (0, 0, 0.03), 0.006, g)
        box("tab", (0.1, 0.03, 0.014), m["solder"], (0, -0.06, 0.013), 0.003, g)
        for k in (-1, 0, 1):
            box("leg", (0.013, 0.07, 0.007), m["solder"], (k * 0.0254, 0.078, 0.004), 0.002, g)
    # power cable leaving the board
    for row in (-1, 1):
        cable("lead", [(1.08, row * 0.555, 0.07), (1.5, row * 0.6, 0.16), (2.2, row * 0.95, 0.06), (3.4, row * 1.5, 0.05)], 0.062, m["orange"])
        cylinder("joint", 0.075, 0.05, m["solder"], (1.07, row * 0.555, 0.05), (0, 0, 0), edge=0.02)
    camera((-1.75, -1.95, 1.12), (-0.28, -0.12, 0.03), 62, 0.9, (-0.62, -0.32, 0.09))


def pouch_pack(m):
    foil = imperfect(material("foil", "#c3c8cd", 0.3, 0.85), 5, (0.24, 0.4), 0.12, 7, tint=0.03)
    ink = material("ink", "#33383d", 0.6)
    blue = imperfect(material("frame", "#1b1e21", 0.5), 8, (0.42, 0.56), 0.1, 160)
    n, step, w, h = 14, 0.232, 3.4, 2.5
    for i in range(n):
        y = (i - (n - 1) / 2) * step
        box("cell", (w - 0.2, 0.14, h - 0.2), foil, (0, y, h / 2 + 0.25), 0.06)
        box("seal", (w, 0.012, h), foil, (0, y, h / 2 + 0.25), 0.004)
        box("cold-fin", (w + 0.1, 0.024, h - 0.1), m["alu"], (0, y + step / 2, h / 2 + 0.22), 0.004)
        for s in (-1, 1):
            tab = m["copper"] if s * (1 if i % 2 else -1) > 0 else m["alu"]
            box("tab", (0.72, 0.012, 0.42), tab, (s * 0.85, y, h + 0.42), 0.003)
    for i in range(n - 1):
        s = 1 if i % 2 else -1
        y = (i - (n - 1) / 2 + 0.5) * step
        box("bar", (0.66, step + 0.07, 0.05), m["copper"], (s * 0.85, y, h + 0.6), 0.012)
        for k in (-1, 1):
            cylinder("screw", 0.05, 0.045, m["steel"], (s * 0.85 + k * 0.19, y, h + 0.645), steps=6)
    end = (n * step) / 2 + 0.12
    for s in (-1, 1):
        box("end-plate", (w + 0.5, 0.16, h + 0.35), m["alu"], (0, s * end, h / 2 + 0.22), 0.03)
        box("cap", (w - 0.3, 0.03, 0.2), blue, (0, s * (end + 0.09), h - 0.15), 0.02)
        for x in (-1, 1):
            for z in (0.42, h + 0.05):
                cylinder("nut", 0.1, 0.09, m["steel"], (x * (w / 2 + 0.1), s * (end + 0.12), z), (math.pi / 2, 0, 0), steps=6)
    for x in (-1, 1):
        for z in (0.42, h + 0.05):
            cylinder("rod", 0.045, 2 * end + 0.5, m["steel"], (x * (w / 2 + 0.1), 0, z), (math.pi / 2, 0, 0))
    text("14S  51.8 V", 0.26, ink, (-w / 2 + 0.3, -end - 0.085, h / 2 + 0.25), (math.pi / 2, 0, 0))
    text("Li-polymer, generation 2", 0.15, ink, (-w / 2 + 0.3, -end - 0.085, h / 2 - 0.02), (math.pi / 2, 0, 0))
    box("base", (w + 1.3, 2 * end + 0.8, 0.14), m["case_dark"], (0, 0, 0.0), 0.04)
    # coolant manifold with hoses
    for z, colour in ((0.55, "blue"), (h - 0.4, "red")):
        cylinder("manifold", 0.11, 2 * end - 0.1, m["alu"], (w / 2 + 0.42, 0, z), (math.pi / 2, 0, 0))
        cable("hose", [(w / 2 + 0.42, -end + 0.05, z), (w / 2 + 0.44, -end - 0.4, z), (w / 2 + 0.8, -end - 0.9, z * 0.6), (w / 2 + 1.7, -end - 1.2, 0.05), (w / 2 + 6, -end - 1.6, 0.05)], 0.1, m[colour])
    for s, colour in ((-1, "orange"), (1, "black")):
        y = -s * (n - 1) / 2 * step
        x = -0.85 if s < 0 else 0.85
        cable("lead", [(x, y, h + 0.62), (x - 0.2, y + s * 0.3, h + 1.0), (x - 1.5, y + s * 0.4, h + 0.7), (-w / 2 - 0.8, y + s * 0.2, 1.2), (-w / 2 - 2.0, y, 0.08), (-9, y - 0.4, 0.08)], 0.1, m[colour])
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -0.07))
    floor = bpy.context.object
    floor.is_shadow_catcher = True
    floor.data.materials.append(material("floor", "#e8ebec", 0.6))
    camera((-6.6, -11.2, 7.0), (0.1, -0.1, 1.5), 62, 0.9, (-0.6, -1.4, 2))


def main():
    p = argparse.ArgumentParser()
    p.add_argument("scene", choices=("bms", "pouch"))
    p.add_argument("out")
    p.add_argument("hdri")
    p.add_argument("--width", type=int, default=1400)
    p.add_argument("--samples", type=int, default=128)
    a = p.parse_args()
    reset(a.width, round(a.width * 0.75), a.samples, transparent=a.scene == "pouch")
    studio(a.hdri)
    m = materials()
    (bms_macro if a.scene == "bms" else pouch_pack)(m)
    bpy.context.view_layer.update()
    render(a.out)


if __name__ == "__main__":
    main()
