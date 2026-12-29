"""Hero scene: the station on the wall of a living room in the evening, the neighbourhood behind the window.

python room.py OUT.png MODELS_DIR HDRI --grid on|off [--portrait] [--width 1920] [--samples 160]
"""
import argparse
import json
import math
import random
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from parts import (
    add,
    area_light,
    box,
    cable,
    camera,
    cylinder,
    emission,
    empty,
    imperfect,
    material,
    render,
    reset,
    world,
)


def wood(name, dark, light, scale=1.0, rough=(0.3, 0.45)):
    mat = material(name, light, 0.4)
    nodes, links = mat.node_tree.nodes, mat.node_tree.links
    bsdf = nodes["Principled BSDF"]
    coord, mapping = nodes.new("ShaderNodeTexCoord"), nodes.new("ShaderNodeMapping")
    info = nodes.new("ShaderNodeObjectInfo")
    mapping.inputs["Scale"].default_value = (0.35 * scale, 5 * scale, 5 * scale)
    shift = nodes.new("ShaderNodeVectorMath")
    shift.operation = "SCALE"
    shift.inputs[0].default_value = (37, 11, 53)
    links.new(info.outputs["Random"], shift.inputs["Scale"])
    links.new(shift.outputs[0], mapping.inputs["Location"])
    links.new(coord.outputs["Object"], mapping.inputs["Vector"])
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value, noise.inputs["Detail"].default_value = 1.6, 12
    noise.inputs["Distortion"].default_value = 1.1
    links.new(mapping.outputs["Vector"], noise.inputs["Vector"])
    ramp = nodes.new("ShaderNodeValToRGB")
    from parts import srgb
    ramp.color_ramp.elements[0].position, ramp.color_ramp.elements[0].color = 0.32, (*srgb(dark), 1)
    ramp.color_ramp.elements[1].position, ramp.color_ramp.elements[1].color = 0.68, (*srgb(light), 1)
    links.new(noise.outputs["Fac"], ramp.inputs["Fac"])
    hsv = nodes.new("ShaderNodeHueSaturation")
    value = nodes.new("ShaderNodeMapRange")
    value.inputs["To Min"].default_value, value.inputs["To Max"].default_value = 0.78, 1.14
    links.new(info.outputs["Random"], value.inputs["Value"])
    links.new(value.outputs["Result"], hsv.inputs["Value"])
    links.new(ramp.outputs["Color"], hsv.inputs["Color"])
    links.new(hsv.outputs["Color"], bsdf.inputs["Base Color"])
    rr = nodes.new("ShaderNodeMapRange")
    rr.inputs["To Min"].default_value, rr.inputs["To Max"].default_value = rough
    links.new(noise.outputs["Fac"], rr.inputs["Value"])
    links.new(rr.outputs["Result"], bsdf.inputs["Roughness"])
    bump = nodes.new("ShaderNodeBump")
    bump.inputs["Strength"].default_value, bump.inputs["Distance"].default_value = 0.12, 0.02
    links.new(noise.outputs["Fac"], bump.inputs["Height"])
    links.new(bump.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


def text(body, size, mat, location, rotation, parent=None, align="LEFT"):
    curve = bpy.data.curves.new("text", "FONT")
    curve.body, curve.size, curve.extrude, curve.align_x = body, size, 0.0008, align
    curve.materials.append(mat)
    obj = bpy.data.objects.new("text", curve)
    bpy.context.scene.collection.objects.link(obj)
    obj.location, obj.rotation_euler, obj.parent = location, rotation, parent
    return obj


def import_model(path, location, scale, turn):
    before = set(bpy.data.objects)
    bpy.ops.import_scene.gltf(filepath=str(path))
    new = [o for o in bpy.data.objects if o not in before]
    root = empty("model", location)
    for o in new:
        if o.type == "LIGHT":
            o.data.energy = 0
        if o.parent is None:
            o.parent = root
    root.scale, root.rotation_euler = (scale,) * 3, (0, 0, turn)
    return root, new


# wall is the plane y = 0, the room is y < 0, floor z = 0; 1 unit = 100 mm
WALL_H = 44
WIN_X, WIN_Z, WIN_W, WIN_H = -12.4, 12.9, 12.4, 11.6


def shell(grid_on):
    plaster = imperfect(material("plaster", "#d8d5ce", 0.85), 0.35, (0.78, 0.92), 0.18, 7, tint=0.02)
    white = imperfect(material("trim", "#eceae5", 0.4), 3, (0.32, 0.48), 0.03, 40)
    # wall around the window opening
    x0, x1, z0, z1 = WIN_X - WIN_W / 2, WIN_X + WIN_W / 2, WIN_Z - WIN_H / 2, WIN_Z + WIN_H / 2
    left, right = -34, 24
    for a, b, c, d in ((left, x0, 0, WALL_H), (x1, right, 0, WALL_H), (x0, x1, 0, z0), (x0, x1, z1, WALL_H)):
        box("wall", (b - a, 2, d - c), plaster, ((a + b) / 2, 1, (c + d) / 2), 0)
    box("side-wall", (1, 80, WALL_H), plaster, (right, -39, WALL_H / 2), 0)
    box("side-wall", (1, 80, WALL_H), plaster, (left, -39, WALL_H / 2), 0)
    box("ceiling", (60, 82, 1), plaster, (-5, -39, WALL_H + 0.5), 0)
    box("back", (60, 1, WALL_H), plaster, (-5, -76, WALL_H / 2), 0)
    # oak floor boards along x
    oak = wood("oak", "#8a5f3a", "#c29a6b", 0.5)
    rng = random.Random(3)
    y = -0.7
    while y > -46:
        x = -34 - rng.uniform(0, 12)
        while x < 24:
            length = rng.uniform(11, 19)
            box("board", (length - 0.03, 1.77, 0.2), oak, (x + length / 2, y, -0.1), 0.02)
            x += length
        y -= 1.8
    box("skirting", (58, 0.16, 0.9), white, (-5, -0.08, 0.45), 0.05)
    # window: sill, reveal, frame, handle, glass
    for s in (-1, 1):
        box("frame", (0.75, 0.68, WIN_H - 1.5), white, (WIN_X + s * (WIN_W / 2 - 0.37), 1.0, WIN_Z), 0.08)
        box("frame", (WIN_W, 0.7, 0.75), white, (WIN_X, 1.0, WIN_Z + s * (WIN_H / 2 - 0.37)), 0.08)
        box("sash", (0.55, 0.5, WIN_H - 1.5), white, (WIN_X + s * 0.31, 0.8, WIN_Z), 0.09)
    box("sill", (WIN_W + 1.2, 2.5, 0.3), white, (WIN_X, -0.15, WIN_Z - WIN_H / 2 - 0.05), 0.08)
    handle = material("handle", "#c8c8c8", 0.3, 1)
    box("handle", (0.25, 0.1, 0.7), handle, (WIN_X + 0.32, 0.52, WIN_Z - 0.6), 0.05)
    box("handle", (0.2, 0.16, 1.2), handle, (WIN_X + 0.32, 0.36, WIN_Z - 1.0), 0.07)
    glass = material("glass", "#ffffff", 0.0, 0, Transmission_Weight=1.0, IOR=1.45)
    glass_pane = box("glass", (WIN_W - 1, 0.04, WIN_H - 1), glass, (WIN_X, 1.05, WIN_Z), 0)
    glass_pane.visible_shadow = False
    return plaster, white


def city(grid_on):
    """Apartment blocks with hundreds of windows. With the grid off, only two or three candles stay."""
    rng = random.Random(11)
    facades = [emission(f"facade{i}", c, 0.5) for i, c in enumerate(("#2b303c", "#343743", "#262b38", "#38363d"))]
    dark = material("window-dark", "#0a0f18", 0.15)
    lights = [emission(f"lit{i}", c, s) for i, (c, s) in enumerate((("#ffb35c", 9), ("#ffd29a", 12), ("#ff9a3d", 7), ("#cfe0ff", 6)))]
    candle = emission("candle", "#ff8a2a", 1.1)
    bpy.ops.mesh.primitive_plane_add(size=1)
    pane = bpy.context.object
    pane_mesh = pane.data
    bpy.data.objects.remove(pane)
    meshes = {}
    for mat in (dark, candle, *lights):
        copy = pane_mesh.copy()
        copy.materials.append(mat)
        meshes[mat.name] = copy
    blocks = [(-190, 560, 74, 128), (-108, 620, 80, 160), (-270, 520, 70, 104), (-20, 600, 82, 122), (-345, 640, 66, 172),
              (-60, 820, 120, 186), (-200, 900, 130, 214), (-430, 700, 90, 150), (-330, 980, 150, 196), (60, 700, 80, 150)]
    for bx, by, bw, bh in blocks:
        box("block", (bw, 60, bh), rng.choice(facades), (bx, by, bh / 2 - 130), 0)
        cols, rows = int(bw / 9.5), int(bh / 11.5)
        for c in range(cols):
            for r in range(rows):
                if grid_on:
                    mat = rng.choice(lights) if rng.random() < 0.42 else dark
                else:
                    rng.random()
                    mat = candle if rng.random() < 0.007 else dark
                size = (3.7, 5.2)
                obj = add(meshes[mat.name], "pane", None,
                          (bx - bw / 2 + 5 + c * (bw - 10) / max(1, cols - 1), by - 30.3, r * 11.5 + 6 - 130), (math.pi / 2, 0, 0))
                obj.scale = (*size, 1)
    if grid_on:
        for i in range(16):
            cylinder("street", 1.6, 1.6, lights[2], (-560 + i * 48, 430 + (i % 3) * 22, -92), steps=12)
    # the dusk sky is a big emissive card
    sky = bpy.data.materials.new("sky")
    sky.use_nodes = True
    nodes, links = sky.node_tree.nodes, sky.node_tree.links
    nodes.clear()
    out, emit, ramp = nodes.new("ShaderNodeOutputMaterial"), nodes.new("ShaderNodeEmission"), nodes.new("ShaderNodeValToRGB")
    coord, sep = nodes.new("ShaderNodeTexCoord"), nodes.new("ShaderNodeSeparateXYZ")
    links.new(coord.outputs["Generated"], sep.inputs[0])
    links.new(sep.outputs["Y"], ramp.inputs["Fac"])
    stops = ((0.0, (0.62, 0.27, 0.14)), (0.2, (0.60, 0.27, 0.16)), (0.3, (0.24, 0.19, 0.30)), (0.42, (0.05, 0.10, 0.24)))
    for i, (pos, col) in enumerate(stops):
        e = ramp.color_ramp.elements[i] if i < 2 else ramp.color_ramp.elements.new(pos)
        e.position, e.color = pos, (*col, 1)
    links.new(ramp.outputs["Color"], emit.inputs["Color"])
    emit.inputs["Strength"].default_value = 1.1
    links.new(emit.outputs[0], out.inputs[0])
    bpy.ops.mesh.primitive_plane_add(size=1, location=(-300, 1500, 260), rotation=(math.pi / 2, 0, 0))
    bpy.context.object.scale = (5000, 900, 1)
    bpy.context.object.data.materials.append(sky)


def inverter(grid_on, x, z):
    g = empty("inverter", (x, 0, z))
    shellm = imperfect(material("inv", "#e6e7e7", 0.36), 3, (0.3, 0.42), 0.05, 220)
    dark = imperfect(material("inv-dark", "#1d1f22", 0.4), 5, (0.34, 0.5), 0.08, 180)
    orange = material("inv-orange", "#ff6a00", 0.4)
    box("back", (4.3, 0.5, 6.3), dark, (0, -0.35, 0), 0.05, g)
    for i in range(22):
        box("fin", (0.05, 0.62, 5.9), dark, (-2.1 + i * 0.2, -0.45, 0), 0.01, g)
    box("body", (4.4, 1.15, 5.0), shellm, (0, -1.2, 0.68), 0.16, g)
    box("lower", (4.36, 1.05, 1.2), dark, (0, -1.15, -2.5), 0.1, g)
    box("line", (4.41, 1.02, 0.05), orange, (0, -1.27, -1.86), 0.01, g)
    box("bezel", (1.95, 0.06, 1.35), dark, (0, -1.79, 1.35), 0.06, g)
    screen = emission("screen", "#0b1a22", 0.5)
    box("screen", (1.62, 0.03, 0.86), screen, (0, -1.82, 1.46), 0.02, g)
    ink = emission("lcd", "#8fe8ff", 5)
    warm = emission("lcd-warm", "#ffb050", 6)
    rot = (math.pi / 2, 0, 0)
    text("GRID" if grid_on else "BATTERY", 0.27, ink if grid_on else warm, (-0.7, -1.84, 1.56), rot, g)
    text("230 V   50 Hz", 0.145, ink, (-0.7, -1.84, 1.34), rot, g)
    text("LOAD 182 W", 0.145, ink, (-0.7, -1.84, 1.13), rot, g)
    for i in range(4):
        cylinder("button", 0.065, 0.05, material(f"b{i}", "#3a3d41", 0.4), (-0.48 + i * 0.32, -1.83, 0.86), rot, g)
    led = emission("led", "#39e07a" if grid_on else "#ffa030", 14)
    cylinder("led", 0.04, 0.04, led, (0.82, -1.83, 0.86), rot, g)
    for i in range(3):
        cylinder("gland", 0.19, 0.32, material(f"g{i}", "#2a2c2f", 0.5), (-1.3 + i * 1.3, -1.1, -3.2), parent=g)
    return g


def battery(x):
    g = empty("battery", (x, -2.35, 0))
    case = imperfect(material("bat", "#dcdedf", 0.36), 3, (0.3, 0.42), 0.05, 220)
    dark = imperfect(material("bat-dark", "#1d1f22", 0.42), 5, (0.36, 0.5), 0.08, 180)
    orange = material("bat-orange", "#ff6a00", 0.4)
    w, d, h = 7.0, 3.6, 4.9
    box("plinth", (w - 0.5, d - 0.5, 0.3), dark, (0, 0, 0.15), 0.04, g)
    box("case", (w, d, h), case, (0, 0, 0.3 + h / 2), 0.16, g)
    box("seam", (w + 0.01, 0.03, h - 0.5), dark, (0, -d / 2 + 0.6, 0.3 + h / 2), 0.01, g)
    box("line", (0.09, d + 0.02, h - 0.02), orange, (w / 2 - 1.1, 0, 0.3 + h / 2), 0.02, g)
    for i in range(14):
        box("vent", (0.07, 0.03, 0.9), dark, (-w / 2 + 0.7 + i * 0.17, -d / 2, 1.3), 0.015, g)
    full = emission("bar", "#39e07a", 7)
    for i in range(5):
        box("soc", (0.34, 0.03, 0.09), full if i < 4 else material("bar-off", "#2f3336", 0.4), (-w / 2 + 0.88 + i * 0.44, -d / 2 - 0.005, 4.45), 0.015, g)
    return g


def breaker_box(x, z, white):
    g = empty("breakers", (x, 0, z))
    box("box", (3.4, 0.95, 2.5), white, (0, -0.48, 0), 0.12, g)
    smoke = material("smoke", "#0d0f11", 0.08, 0, Coat_Weight=0.6)
    box("window", (2.7, 0.05, 1.0), smoke, (0, -0.97, 0.05), 0.03, g)
    for i in range(7):
        on = material(f"brk{i}", "#e8e8e6", 0.4)
        box("breaker", (0.33, 0.04, 0.8), on, (-1.08 + i * 0.36, -1.0, 0.05), 0.02, g)
        box("lever", (0.16, 0.12, 0.2), material(f"lev{i}", "#1b1d20" if i else "#ff6a00", 0.4), (-1.08 + i * 0.36, -1.06, 0.14), 0.03, g)
    return g


def furnish(models, white, grid_on):
    oak = wood("oak-top", "#7a5233", "#b98d5d", 0.8, (0.25, 0.4))
    # low sideboard under the window: router, laptop, lamp, plant
    bx, by, bz = -13.4, -2.9, 5.3
    box("top", (13.4, 4.2, 0.28), oak, (bx, by, bz), 0.04)
    for s in (-1, 1):
        box("side", (0.26, 4.0, 3.9), oak, (bx + s * 6.45, by, bz - 2.05), 0.04)
    for i in range(3):
        box("door", (4.2, 0.2, 3.6), white, (bx - 4.27 + i * 4.27, by - 1.95, bz - 2.05), 0.05)
        cylinder("knob", 0.13, 0.22, material(f"knob{i}", "#b08d57", 0.3, 1), (bx - 2.6 + i * 4.27, by - 2.14, bz - 0.9), (math.pi / 2, 0, 0))
    box("bottom", (12.9, 4.0, 0.26), oak, (bx, by, bz - 4.0), 0.04)
    for sx in (-1, 1):
        for sy in (-1, 1):
            cylinder("leg", 0.17, 1.2, oak, (bx + sx * 5.9, by + sy * 1.6, 0.6))
    top = bz + 0.14
    # laptop, switched on
    alu = imperfect(material("laptop", "#a9adb2", 0.35, 1), 10, (0.3, 0.42))
    lx, ly = -12.4, -3.2
    turn = math.radians(-12)
    g = empty("laptop", (lx, ly, top))
    g.rotation_euler = (0, 0, turn)
    box("base", (3.2, 2.2, 0.13), alu, (0, 0, 0.065), 0.05, g)
    box("keys", (2.8, 1.05, 0.02), material("keys", "#17181a", 0.5), (0, 0.3, 0.135), 0.02, g)
    lid = empty("hinge", (0, 1.08, 0.13), g)
    lid.rotation_euler = (math.radians(-18), 0, 0)
    box("lid", (3.2, 0.08, 2.1), alu, (0, 0.03, 1.05), 0.03, lid)
    box("screen", (3.0, 0.02, 1.86), emission("laptop-screen", "#e8f2ff", 1.7), (0, -0.02, 1.08), 0, lid)
    dark_ui = emission("ui", "#1c4a6b", 0.9)
    for i, w in enumerate((1.4, 2.2, 1.9, 2.4, 1.1, 1.7)):
        box("line", (w, 0.004, 0.08), dark_ui, (-1.3 + w / 2, -0.034, 1.8 - i * 0.24), 0, lid)
    # router with LEDs
    r = empty("router", (-17.6, -2.6, top))
    box("router", (2.2, 1.4, 0.34), imperfect(material("router", "#f0f0ee", 0.35), 4, (0.3, 0.4)), (0, 0, 0.19), 0.14, r)
    for i in range(5):
        cylinder("led", 0.028, 0.02, emission(f"rled{i}", "#4dff8c", 18), (-0.7 + i * 0.24, -0.705, 0.2), (math.pi / 2, 0, 0), r, steps=12)
    for s in (-1, 1):
        box("antenna", (0.14, 0.09, 1.9), white, (s * 0.95, 0.68, 1.1), 0.04, r, (0, math.radians(s * 7), 0))
    # books and mug
    for i, (c, h) in enumerate((("#7b2d26", 0.26), ("#d8cfb8", 0.2), ("#28465c", 0.3))):
        box("book", (2.1 - i * 0.12, 1.5, h), material(f"book{i}", c, 0.7), (-9.0, -3.3, top + sum((0.26, 0.2, 0.3)[:i]) + h / 2), 0.03, rotation=(0, 0, 0.12 * i))
    # reading lamp: brass stem, linen shade, warm bulb
    brass = imperfect(material("brass", "#c69c5b", 0.25, 1), 8, (0.18, 0.34))
    cylinder("lamp-base", 0.75, 0.16, brass, (-18.9 + 1.5 - 1.9, -3.5, top + 0.08))
    lamp_x, lamp_y = -19.3, -3.5
    cylinder("lamp-stem", 0.07, 3.0, brass, (lamp_x, lamp_y, top + 1.6))
    linen = material("linen", "#f3e2c4", 0.9, 0, Transmission_Weight=0.0, Subsurface_Weight=0.0)
    bsdf = linen.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Emission Color"].default_value = (1.0, 0.56, 0.24, 1)
    bsdf.inputs["Emission Strength"].default_value = 1.6
    from parts import lathe
    shade = lathe("shade", [(1.3, 0, 0), (0.95, 1.7, 0), (0.92, 1.7, 0), (1.27, 0, 0)], [linen], 72)
    add(shade, "shade", None, (lamp_x, lamp_y, top + 2.6))
    bulb = bpy.data.lights.new("bulb", "POINT")
    bulb.energy, bulb.color, bulb.shadow_soft_size = 620, (1.0, 0.66, 0.36), 0.3
    o = bpy.data.objects.new("bulb", bulb)
    bpy.context.scene.collection.objects.link(o)
    o.location = (lamp_x, lamp_y, top + 3.3)
    import_model(models / "DiffuseTransmissionPlant/glTF-Binary/DiffuseTransmissionPlant.glb", (11.6, -3.4, 0), 7.6, 0.6)


def main():
    p = argparse.ArgumentParser()
    p.add_argument("out")
    p.add_argument("models", type=Path)
    p.add_argument("hdri")
    p.add_argument("--grid", choices=("on", "off"), default="on")
    p.add_argument("--portrait", action="store_true")
    p.add_argument("--width", type=int, default=1920)
    p.add_argument("--samples", type=int, default=160)
    a = p.parse_args()
    grid_on = a.grid == "on"
    height = round(a.width * (1.9 if a.portrait else 0.5625))
    scene = reset(a.width, height, a.samples)
    scene.view_settings.exposure = 0.6
    world(a.hdri, 0.012)
    _, white = shell(grid_on)
    city(grid_on)
    inv_x = 1.2
    inverter(grid_on, inv_x, 13.6)
    breaker_box(inv_x + 5.2, 13.6, white)
    battery(inv_x + 0.6)
    # surface conduits and the orange battery cables
    box("conduit", (0.6, 0.35, 11.6), white, (inv_x + 6.2, -0.18, 6.6), 0.04)
    orange, black = imperfect(material("hv", "#ff6a00", 0.45), 8, (0.4, 0.52)), material("cab", "#17181a", 0.45)
    for i, m in enumerate((orange, black)):
        cable("battery-cable", [(inv_x - 1.3 + i * 1.3, -1.1, 10.3), (inv_x - 1.3 + i * 1.3, -0.95, 9.0),
                                (inv_x - 0.6 + i * 0.7, -0.6, 7.3), (inv_x - 0.6 + i * 0.7, -1.2, 5.6), (inv_x - 0.5 + i * 0.7, -2.0, 5.1)], 0.17, m)
    cable("ac-cable", [(inv_x + 1.3, -1.1, 10.3), (inv_x + 1.5, -0.9, 9.4), (inv_x + 3.4, -0.4, 9.2), (inv_x + 5.0, -0.4, 10.6), (inv_x + 5.0, -0.45, 12.4)], 0.12, material("ac", "#e4e4e2", 0.45))
    furnish(a.models, white, grid_on)
    # ceiling light out of frame: identical in both states, that is the whole point
    area_light((-1, -15, 30), (0, -5, 0), 5, 2100, (1.0, 0.80, 0.58))
    area_light((16, -30, 22), (0, 0, 9), 12, 1300, (1.0, 0.86, 0.70))
    if a.portrait:
        cam = camera((-3.0, -62, 14.5), (-3.4, 0, 13.6), 36, 0.3, (1, -2, 12))
    else:
        cam = camera((-3.2, -56, 13.6), (-4.4, 0, 12.6), 35, 0.3, (1, -2, 12))
    cam.data.clip_end = 6000
    bpy.context.view_layer.update()
    if grid_on:
        render(a.out)
        return
    # grid off: only the window and the inverter display change, so only these two patches are rendered
    regions = {
        "window": ((WIN_X - WIN_W / 2, WIN_Z - WIN_H / 2), (WIN_X + WIN_W / 2, WIN_Z + WIN_H / 2), 0.9),
        "display": ((inv_x - 1.0, 14.2), (inv_x + 1.0, 15.7), -1.8),
    }
    out, boxes = Path(a.out), {}
    for name, (low, high, y) in regions.items():
        pts = [world_to_camera_view(scene, cam, Vector((x, y, z))) for x in (low[0], high[0]) for z in (low[1], high[1])]
        x0, x1 = (round(f(p.x for p in pts) * a.width) / a.width for f in (min, max))
        y0, y1 = (round(f(p.y for p in pts) * height) / height for f in (min, max))
        r = scene.render
        r.use_border = r.use_crop_to_border = True
        r.border_min_x, r.border_max_x, r.border_min_y, r.border_max_y = x0, x1, y0, y1
        render(out.with_name(f"{out.stem}-{name}.png"))
        boxes[name] = {"left": x0, "top": 1 - y1, "width": x1 - x0, "height": y1 - y0}
    out.with_suffix(".json").write_text(json.dumps(boxes, indent=1))


if __name__ == "__main__":
    main()
