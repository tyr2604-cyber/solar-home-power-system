"""Generation 1 battery, 14S40P: 560 cells of type 21700. Builds the pack as separate layers that can be pulled apart."""
import math
import random

import bpy
from parts import add, box, cable, cylinder, empty, imperfect, lathe, material, perforated

PITCH = 0.23            # 23 mm between cell centres
CELLS_X, CELLS_Y = 4, 10
MODULES_X, MODULES_Y = 7, 2
GAP = 0.05
MOD_X, MOD_Y = CELLS_X * PITCH + GAP, CELLS_Y * PITCH + GAP
PACK_X, PACK_Y = MODULES_X * MOD_X, MODULES_Y * MOD_Y


def materials():
    m = {
        "wrap": imperfect(material("wrap", "#8d99a6", 0.3, 0.3, Coat_Weight=0.4), 3, (0.24, 0.34), tint=0.02),
        "nickel": imperfect(material("nickel", "#d2cfc8", 0.25, 1.0), 1.4, (0.2, 0.32), 0.03, 60, tint=0.03),
        "copper": imperfect(material("copper", "#e39b73", 0.25, 1.0), 1.2, (0.18, 0.3), 0.03, 60, tint=0.04),
        "steel": imperfect(material("steel", "#b9bdc2", 0.3, 1.0), 20, (0.22, 0.4), 0.1, 40, (1, 14, 1)),
        "alu": imperfect(material("alu", "#cfd3d6", 0.3, 1.0), 12, (0.28, 0.46), 0.12, 50, (1, 22, 1)),
        "holder": imperfect(material("holder", "#16181a", 0.5), 12, (0.4, 0.58), 0.12, 120),
        "fr4": imperfect(material("fr4", "#d9c24a", 0.38, 0, Subsurface_Weight=0.08), 3, (0.32, 0.46), 0.05, 150, tint=0.04),
        "ring": material("ring", "#e9e7e0", 0.5),
        "case": imperfect(material("case", "#d9dcde", 0.42), 4, (0.36, 0.48), 0.1, 260),
        "case_dark": imperfect(material("case_dark", "#25282b", 0.45), 4, (0.38, 0.5), 0.1, 260),
        "pcb": imperfect(material("pcb", "#0d3b2c", 0.32, 0, Coat_Weight=0.5), 6, (0.24, 0.36), 0.05, 100),
        "chip": imperfect(material("chip", "#1a1b1d", 0.5), 30, (0.45, 0.6), 0.1, 200),
        "orange": imperfect(material("orange", "#ff6a00", 0.42), 10, (0.36, 0.5), 0.05, 100),
        "red": material("red", "#c3151b", 0.4), "black": material("black", "#141517", 0.42),
        "white": material("white", "#efede6", 0.42), "blue": material("blue", "#1c6fd0", 0.35),
        "weld": material("weld", "#5d564d", 0.55, 0.9),
        "solder": material("solder", "#cfd0d0", 0.2, 1.0),
        "gold": material("gold", "#d8b060", 0.25, 1.0),
    }
    return m


def cell_mesh(m):
    """0 wrap, 1 metal, 2 insulator ring; positive terminal up"""
    profile = [(0, 0, 1), (0.088, 0, 1), (0.092, 0.002, 0), (0.101, 0.002, 0), (0.105, 0.007, 0), (0.105, 0.645, 0),
               (0.1005, 0.652, 0), (0.1005, 0.660, 0), (0.105, 0.667, 0), (0.105, 0.692, 0), (0.101, 0.699, 0),
               (0.090, 0.700, 2), (0.0885, 0.6985, 2), (0.066, 0.6975, 1), (0.064, 0.691, 1), (0.050, 0.691, 1),
               (0.046, 0.703, 1), (0.043, 0.706, 1), (0, 0.706, 1)]
    return lathe("cell", profile, [m["wrap"], m["nickel"], m["ring"]], 40)


def weld_mesh(m):
    return lathe("weld", [(0, 0.0012, 0), (0.0055, 0.0008, 0), (0.008, 0.0016, 0), (0.0095, 0, 0)], [m["weld"]], 14)


def module_centres():
    for ix in range(MODULES_X):
        for iy in range(MODULES_Y):
            yield ix, iy, (ix - (MODULES_X - 1) / 2) * MOD_X, (iy - (MODULES_Y - 1) / 2) * MOD_Y


def cell_offsets():
    for cx in range(CELLS_X):
        for cy in range(CELLS_Y):
            yield (cx - (CELLS_X - 1) / 2) * PITCH, (cy - (CELLS_Y - 1) / 2) * PITCH


def bms(m, parent):
    """BMS board: two MOSFET rows on heat spreaders, shunts, controller, balance connector"""
    rng = random.Random(4)
    g = empty("bms-board", parent=parent)
    box("pcb", (2.5, 1.5, 0.016), m["pcb"], (0, 0, 0), 0.003, g)
    for x in (-1.18, 1.18):
        for y in (-0.68, 0.68):
            cylinder("hole", 0.03, 0.02, m["gold"], (x, y, 0), parent=g)
    for row in (-1, 1):
        box("spreader", (2.05, 0.2, 0.05), m["alu"], (0, row * 0.32, 0.035), 0.006, g)
        box("bus", (2.3, 0.13, 0.02), m["copper"], (0, row * 0.555, 0.02), 0.004, g)
        for i in range(12):
            x = -0.94 + i * 0.171
            box("fet", (0.1, 0.092, 0.045), m["chip"], (x, row * 0.32, 0.083), 0.006, g)
            box("tab", (0.1, 0.03, 0.014), m["solder"], (x, row * (0.32 - 0.06), 0.066), 0.003, g)
            for k in (-1, 0, 1):
                box("leg", (0.013, 0.07, 0.007), m["solder"], (x + k * 0.0254, row * (0.32 + 0.078), 0.03), 0.002, g)
            box("solder", (0.075, 0.03, 0.012), m["solder"], (x, row * 0.425, 0.013), 0.005, g)
    box("mcu", (0.2, 0.2, 0.024), m["chip"], (-0.45, 0, 0.02), 0.003, g)
    for side in range(4):
        for k in range(12):
            u = (k - 5.5) * 0.0145
            x, y = ((u, 0.112), (0.112, u), (u, -0.112), (-0.112, u))[side]
            size = (0.006, 0.026, 0.005) if side % 2 == 0 else (0.026, 0.006, 0.005)
            box("pin", size, m["solder"], (-0.45 + x, y, 0.011), 0, g)
    for x, s in ((-0.85, 0.13), (0.02, 0.1), (0.2, 0.1)):
        box("ic", (s, 0.09, 0.02), m["chip"], (x, 0.02, 0.018), 0.003, g)
    for _ in range(70):
        x, y = rng.uniform(-1.1, 1.1), rng.uniform(-0.17, 0.17)
        if min(abs(x + 0.45), abs(x + 0.85), abs(x - 0.02), abs(x - 0.2)) < 0.13 or x > 0.55:
            continue
        turn = rng.choice((0, math.pi / 2))
        body = rng.choice(("chip", "chip", "gold"))
        box("smd", (0.022, 0.014, 0.01), m[body], (x, y, 0.013), 0.002, g, (0, 0, turn))
        box("smd-pads", (0.034, 0.013, 0.006), m["solder"], (x, y, 0.011), 0.002, g, (0, 0, turn))
    for x in (0.62, 0.78):
        cylinder("cap", 0.055, 0.13, m["chip"], (x, 0.02, 0.075), parent=g)
        cylinder("cap-top", 0.05, 0.004, m["steel"], (x, 0.02, 0.141), parent=g)
    box("connector", (0.44, 0.09, 0.09), m["white"], (1.0, -0.05, 0.05), 0.006, g)
    return g


def build(balance_wires=True):
    """Returns {layer name: empty}. Layer empties sit at z = 0; the parts carry their assembled height."""
    m = materials()
    names = ("tray", "cooling", "nickel_low", "fr4_low", "holder_low", "cells", "holder_top", "fr4_top", "nickel_top",
             "copper", "bms", "lid")
    layers = {n: empty(n) for n in names}

    cell, weld = cell_mesh(m), weld_mesh(m)
    holder = perforated("holder", CELLS_X, CELLS_Y, PITCH, 0.1065, 0.09, m["holder"], 0.012)
    fr4 = perforated("fr4", CELLS_X, CELLS_Y, PITCH, 0.072, 0.012, m["fr4"], 0.012)
    nickel = perforated("nickel", CELLS_X, CELLS_Y, PITCH, 0.047, 0.004, m["nickel"], -0.02, True, True)
    base = 0.20
    top = base + 0.70
    for ix, iy, x, y in module_centres():
        flipped = (ix + iy) % 2 == 1
        add(holder, "holder", None, (x, y, base + 0.055), parent=layers["holder_low"])
        add(holder, "holder", None, (x, y, top - 0.055), parent=layers["holder_top"])
        add(fr4, "fr4", None, (x, y, base - 0.009), parent=layers["fr4_low"])
        add(fr4, "fr4", None, (x, y, top + 0.012), parent=layers["fr4_top"])
        add(nickel, "nickel", None, (x, y, base - 0.02), parent=layers["nickel_low"])
        add(nickel, "nickel", None, (x, y, top + 0.022), parent=layers["nickel_top"])
        for i, (ox, oy) in enumerate(cell_offsets()):
            spin = (ix * 7 + iy * 3 + i) * 1.7
            rotation = (math.pi, 0, spin) if flipped else (0, 0, spin)
            add(cell, "cell", None, (x + ox, y + oy, top if flipped else base), rotation, layers["cells"])
            for k in (-1, 1):
                add(weld, "weld", None, (x + ox + k * 0.018, y + oy, top + 0.0245), parent=layers["nickel_top"])

    # series links: copper strips that join neighbouring groups, folded over the module gap
    z = top + 0.030
    for iy in range(MODULES_Y):
        y = (iy - 0.5) * MOD_Y
        for ix in range(iy, MODULES_X - 1, 2):
            x = (ix - (MODULES_X - 1) / 2 + 0.5) * MOD_X
            for k in range(CELLS_Y - 1):
                yy = y + (k - (CELLS_Y - 2) / 2) * PITCH
                box("link", (0.42, 0.085, 0.006), m["copper"], (x, yy, z), 0.002, layers["copper"])
    x_end = (MODULES_X - 1) / 2 * MOD_X
    for side, y0 in ((1, 0.5 * MOD_Y), (1, -0.5 * MOD_Y)):
        box("main-bus", (0.2, 2.1, 0.03), m["copper"], (side * (x_end + 0.3), y0, z + 0.014), 0.006, layers["copper"])
        for dy in (-0.7, 0, 0.7):
            cylinder("bolt", 0.06, 0.05, m["steel"], (side * (x_end + 0.3), y0 + dy, z + 0.05), parent=layers["copper"], steps=6)
            cylinder("washer", 0.085, 0.01, m["steel"], (side * (x_end + 0.3), y0 + dy, z + 0.032), parent=layers["copper"])
    box("end-link", (0.2, 4.3, 0.03), m["copper"], (-(x_end + 0.3), 0, z + 0.014), 0.006, layers["copper"])

    # BMS on stand-offs, balance harness, main cables
    board = bms(m, layers["bms"])
    board.location = (0.3, 0, top + 0.27)
    for x in (-1.18, 1.18):
        for y in (-0.68, 0.68):
            cylinder("standoff", 0.035, 0.2, m["gold"], (0.3 + x, y, top + 0.165), parent=layers["bms"], steps=6)
    zb = top + 0.33
    if balance_wires:
        for i in range(15):
            colour = "red" if i == 14 else "black" if i == 0 else "white"
            side = -1 if i % 2 else 1
            column = (i // 2 - (MODULES_X - 1) / 2) * MOD_X * 0.92
            start = (1.3 + (i - 7) * 0.028, -0.05, zb + 0.02)
            lane = 1.02 + 0.022 * (i // 2)
            cable("balance", [start, (start[0], side * 0.35, zb + 0.09), (start[0] + 0.12 * (1 if column > start[0] else -1), side * lane, zb - 0.12),
                              ((start[0] + column) / 2, side * lane, zb - 0.24), (column, side * (lane + 0.06), top + 0.1),
                              (column, side * (lane + 0.3), top + 0.05)], 0.009, m[colour], layers["bms"])
    for sign in (-1, 1):
        cable("power", [(1.35, sign * 0.555, zb - 0.02), (2.1, sign * 0.62, zb + 0.1), (2.9, sign * 0.95, zb - 0.02),
                        (3.3, sign * 1.17, top + 0.11)], 0.055, m["orange"], layers["bms"])
        box("lug", (0.26, 0.13, 0.02), m["solder"], (3.3, sign * 1.17, top + 0.1), 0.008, layers["bms"])

    # cooling plate with a serpentine tube
    box("cold-plate", (PACK_X, PACK_Y, 0.03), m["alu"], (0, 0, 0.15), 0.006, layers["cooling"])
    pts, passes = [], 8
    for i in range(passes):
        yy = (i / (passes - 1) - 0.5) * (PACK_Y - 0.6)
        ends = (-PACK_X / 2 + 0.4, PACK_X / 2 - 0.4)
        ends = ends if i % 2 == 0 else ends[::-1]
        pts += [(ends[0], yy, 0.1), (ends[1], yy, 0.1)]
    tube = cable("tube", pts, 0.045, m["copper"], layers["cooling"])
    for bp in tube.data.splines[0].bezier_points:
        bp.handle_left_type = bp.handle_right_type = "VECTOR"

    # enclosure
    w, d, h = PACK_X + 0.36, PACK_Y + 0.36, 1.18
    t = 0.03
    tray = layers["tray"]
    box("floor", (w, d, t), m["case"], (0, 0, 0.02), 0.008, tray)
    for s in (-1, 1):
        box("wall", (t, d, h), m["case"], (s * (w / 2 - t / 2), 0, h / 2), 0.01, tray)
        box("wall", (w - 2 * t, t, h), m["case"], (0, s * (d / 2 - t / 2), h / 2), 0.01, tray)
        for k in (-1, 1):
            cylinder("foot", 0.14, 0.06, m["black"], (s * (w / 2 - 0.4), k * (d / 2 - 0.4), -0.025), parent=tray)
    for i in range(9):
        box("vent", (0.05, 0.02, 0.5), m["black"], (-w / 2 + 0.7 + i * 0.13, -d / 2 - 0.003, 0.62), 0.008, tray)
    for i, colour in enumerate(("red", "black")):
        x = w / 2 - 1.3 + i * 0.5
        cylinder("socket", 0.13, 0.08, m["black"], (x, -d / 2 - 0.03, 0.62), (math.pi / 2, 0, 0), tray)
        cylinder("socket-ring", 0.095, 0.05, m["orange" if colour == "red" else "case_dark"], (x, -d / 2 - 0.07, 0.62), (math.pi / 2, 0, 0), tray)
        cylinder("socket-pin", 0.045, 0.06, m["gold"], (x, -d / 2 - 0.08, 0.62), (math.pi / 2, 0, 0), tray)
    lid = layers["lid"]
    lid_z = h + 0.32
    box("lid", (w + 0.02, d + 0.02, t), m["case"], (0, 0, lid_z + 0.14), 0.014, lid)
    for s in (-1, 1):
        box("lid-skirt", (t, d + 0.02, 0.44), m["case"], (s * (w / 2 - 0.005), 0, lid_z - 0.07), 0.01, lid)
        box("lid-skirt", (w - 0.04, t, 0.44), m["case"], (0, s * (d / 2 - 0.005), lid_z - 0.07), 0.01, lid)
        for k in range(4):
            cylinder("screw", 0.04, 0.02, m["steel"], ((k - 1.5) * (w - 0.6) / 3, s * (d / 2 + 0.013), lid_z - 0.1), (math.pi / 2, 0, 0), lid)
    box("stripe", (0.1, d + 0.022, 0.004), m["orange"], (w / 2 - 0.7, 0, lid_z + 0.155), 0.001, lid)
    bpy.context.view_layer.update()
    return layers, m
