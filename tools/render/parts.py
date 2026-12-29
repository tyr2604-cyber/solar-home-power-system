"""Shared Blender building blocks: materials, perforated plates, lathed parts, cables, scene set-up.

Units: 1 Blender unit = 100 mm.
"""
import math

import bmesh
import bpy
from mathutils import Vector


# ---------------------------------------------------------------- materials
def material(name, color, rough=0.5, metal=0.0, **extra):
    mat = bpy.data.materials.new(name)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Base Color"].default_value = (*srgb(color), 1)
    bsdf.inputs["Roughness"].default_value = rough
    bsdf.inputs["Metallic"].default_value = metal
    for key, value in extra.items():
        bsdf.inputs[key.replace("_", " ")].default_value = value
    return mat


def srgb(hex_color):
    channels = (int(hex_color[i : i + 2], 16) / 255 for i in (1, 3, 5))
    return tuple(c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels)


def emission(name, color, strength):
    mat = material(name, "#000000", 0.4)
    bsdf = mat.node_tree.nodes["Principled BSDF"]
    bsdf.inputs["Emission Color"].default_value = (*srgb(color), 1)
    bsdf.inputs["Emission Strength"].default_value = strength
    return mat


def imperfect(mat, scale=6.0, rough=(0.25, 0.45), bump=0.0, bump_scale=60.0, stretch=(1, 1, 1), tint=0.0):
    """Break up a clean material: noise-driven roughness, fine bump, optional brushed stretch and tint."""
    tree = mat.node_tree
    nodes, links = tree.nodes, tree.links
    bsdf = nodes["Principled BSDF"]
    coord = nodes.new("ShaderNodeTexCoord")
    mapping = nodes.new("ShaderNodeMapping")
    mapping.inputs["Scale"].default_value = stretch
    links.new(coord.outputs["Object"], mapping.inputs["Vector"])
    noise = nodes.new("ShaderNodeTexNoise")
    noise.inputs["Scale"].default_value = scale
    noise.inputs["Detail"].default_value = 8
    links.new(mapping.outputs["Vector"], noise.inputs["Vector"])
    ramp = nodes.new("ShaderNodeMapRange")
    ramp.inputs["From Min"].default_value, ramp.inputs["From Max"].default_value = 0.3, 0.7
    ramp.inputs["To Min"].default_value, ramp.inputs["To Max"].default_value = rough
    links.new(noise.outputs["Fac"], ramp.inputs["Value"])
    links.new(ramp.outputs["Result"], bsdf.inputs["Roughness"])
    if tint:
        base = tuple(bsdf.inputs["Base Color"].default_value)
        mix = nodes.new("ShaderNodeMix")
        mix.data_type = "RGBA"
        mix.inputs["A"].default_value = tuple(c * (1 - tint) for c in base[:3]) + (1,)
        mix.inputs["B"].default_value = tuple(min(1, c * (1 + tint)) for c in base[:3]) + (1,)
        links.new(noise.outputs["Fac"], mix.inputs["Factor"])
        links.new(mix.outputs["Result"], bsdf.inputs["Base Color"])
    if bump:
        fine = nodes.new("ShaderNodeTexNoise")
        fine.inputs["Scale"].default_value = bump_scale
        links.new(mapping.outputs["Vector"], fine.inputs["Vector"])
        node = nodes.new("ShaderNodeBump")
        node.inputs["Strength"].default_value = bump
        node.inputs["Distance"].default_value = 0.01
        links.new(fine.outputs["Fac"], node.inputs["Height"])
        links.new(node.outputs["Normal"], bsdf.inputs["Normal"])
    return mat


# ---------------------------------------------------------------- geometry
def add(mesh, name, mat, location=(0, 0, 0), rotation=(0, 0, 0), parent=None):
    obj = bpy.data.objects.new(name, mesh)
    bpy.context.scene.collection.objects.link(obj)
    if mat and not mesh.materials:
        mesh.materials.append(mat)
    obj.location, obj.rotation_euler, obj.parent = location, rotation, parent
    return obj


def smooth(mesh, angle=40):
    mesh.shade_smooth()
    mesh.set_sharp_from_angle(angle=math.radians(angle))


def bevel(obj, width, segments=3):
    mod = obj.modifiers.new("bevel", "BEVEL")
    mod.width, mod.segments, mod.limit_method, mod.angle_limit = width, segments, "ANGLE", math.radians(40)
    mod.harden_normals = True
    smooth(obj.data)
    return obj


def box(name, size, mat, location=(0, 0, 0), edge=0.01, parent=None, rotation=(0, 0, 0)):
    bm = bmesh.new()
    bmesh.ops.create_cube(bm, size=1)
    bmesh.ops.scale(bm, vec=size, verts=bm.verts)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    obj = add(mesh, name, mat, location, rotation, parent)
    return bevel(obj, edge) if edge else obj


def lathe(name, profile, mats, steps=48):
    """profile: [(radius, z, material index of the segment that starts here)], from the axis outwards"""
    bm = bmesh.new()
    rings = []
    for radius, z, _ in profile:
        if radius < 1e-6:
            rings.append([bm.verts.new((0, 0, z))])
        else:
            rings.append([bm.verts.new((radius * math.cos(a), radius * math.sin(a), z))
                          for a in (2 * math.pi * i / steps for i in range(steps))])
    for (lower, upper), (_, _, index) in zip(zip(rings, rings[1:], strict=False), profile, strict=False):
        for i in range(steps):
            j = (i + 1) % steps
            corners = [lower[i % len(lower)], lower[j % len(lower)], upper[j % len(upper)], upper[i % len(upper)]]
            unique = list(dict.fromkeys(corners))
            if len(unique) > 2:
                bm.faces.new(unique).material_index = index
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    mesh = bpy.data.meshes.new(name)
    bm.to_mesh(mesh)
    bm.free()
    for mat in mats:
        mesh.materials.append(mat)
    smooth(mesh, 35)
    return mesh


def cylinder(name, radius, height, mat, location=(0, 0, 0), rotation=(0, 0, 0), parent=None, edge=0.006, steps=48):
    e = min(edge, radius / 3, height / 3)
    half = height / 2
    profile = [(0, -half, 0), (radius - e, -half, 0), (radius, -half + e, 0), (radius, half - e, 0),
               (radius - e, half, 0), (0, half, 0)]
    return add(lathe(name, profile, [mat], steps), name, None, location, rotation, parent)


def perforated(name, columns, rows, pitch, hole, thickness, mat, margin=0.0, square=False, inset=False, segments=32):
    """Flat plate with one hole per cell. `inset`: holes sit between the cells instead of on them."""
    bm = bmesh.new()
    half = pitch / 2
    if inset:
        columns, rows = columns - 1, rows - 1
    n = segments

    def outline(cx, cy, z):
        outer, inner = [], []
        for i in range(n):
            a = 2 * math.pi * (i + 0.5) / n
            c, s = math.cos(a), math.sin(a)
            k = half / max(abs(c), abs(s))
            outer.append(bm.verts.new((cx + c * k, cy + s * k, z)))
            r = hole / max(abs(c), abs(s)) ** 0.9 if square else hole
            inner.append(bm.verts.new((cx + c * r, cy + s * r, z)))
        # exact tile corners keep neighbouring tiles watertight
        for v in outer:
            dx, dy = v.co.x - cx, v.co.y - cy
            if abs(abs(dx) - abs(dy)) < half * 2.2 * math.pi / n:
                v.co.x, v.co.y = cx + math.copysign(half, dx), cy + math.copysign(half, dy)
        return outer, inner

    z0, z1 = -thickness / 2, thickness / 2
    for col in range(columns):
        for row in range(rows):
            cx, cy = (col - (columns - 1) / 2) * pitch, (row - (rows - 1) / 2) * pitch
            lo_o, lo_i = outline(cx, cy, z0)
            hi_o, hi_i = outline(cx, cy, z1)
            for i in range(n):
                j = (i + 1) % n
                quads = [(hi_o[i], hi_o[j], hi_i[j], hi_i[i]), (lo_o[j], lo_o[i], lo_i[i], lo_i[j]),
                         (hi_i[i], hi_i[j], lo_i[j], lo_i[i])]
                for quad in quads:
                    if len({tuple(round(x, 6) for x in v.co) for v in quad}) >= 3:
                        try:
                            bm.faces.new(quad)
                        except ValueError:
                            pass
    width, depth = columns * half, rows * half
    m = margin + (half if inset else 0)
    bmesh.ops.remove_doubles(bm, verts=bm.verts, dist=1e-5)
    # frame around the tiles
    corners = [(-width, -depth), (width, -depth), (width, depth), (-width, depth)]
    outer = [(-width - m, -depth - m), (width + m, -depth - m), (width + m, depth + m), (-width - m, depth + m)]
    for i in range(4):
        j = (i + 1) % 4
        a, b, c, d = corners[i], corners[j], outer[j], outer[i]
        if m:
            bm.faces.new([bm.verts.new((*p, z1)) for p in (d, c, b, a)])
            bm.faces.new([bm.verts.new((*p, z0)) for p in (a, b, c, d)])
        bm.faces.new([bm.verts.new(v) for v in ((*d, z0), (*c, z0), (*c, z1), (*d, z1))])
    mesh = bpy.data.meshes.new(name)
    bmesh.ops.recalc_face_normals(bm, faces=bm.faces)
    bm.to_mesh(mesh)
    bm.free()
    mesh.materials.append(mat)
    smooth(mesh, 35)
    return mesh


def cable(name, points, radius, mat, parent=None):
    curve = bpy.data.curves.new(name, "CURVE")
    curve.dimensions, curve.bevel_depth, curve.bevel_resolution, curve.resolution_u = "3D", radius, 6, 24
    curve.use_fill_caps = True
    spline = curve.splines.new("BEZIER")
    spline.bezier_points.add(len(points) - 1)
    for bp, co in zip(spline.bezier_points, points, strict=False):
        bp.co, bp.handle_left_type, bp.handle_right_type = co, "AUTO", "AUTO"
    curve.materials.append(mat)
    obj = bpy.data.objects.new(name, curve)
    bpy.context.scene.collection.objects.link(obj)
    obj.parent = parent
    return obj


def empty(name, location=(0, 0, 0), parent=None):
    obj = bpy.data.objects.new(name, None)
    bpy.context.scene.collection.objects.link(obj)
    obj.location, obj.parent = location, parent
    return obj


# ---------------------------------------------------------------- scene
def reset(width, height, samples, transparent=False):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    scene = bpy.context.scene
    scene.render.engine = "CYCLES"
    scene.cycles.device = "CPU"
    scene.cycles.samples = samples
    scene.cycles.adaptive_threshold = 0.02
    scene.cycles.use_denoising = True
    scene.cycles.denoiser = "OPENIMAGEDENOISE"
    scene.cycles.max_bounces, scene.cycles.diffuse_bounces, scene.cycles.glossy_bounces = 8, 3, 5
    scene.cycles.sample_clamp_indirect = 6
    scene.cycles.caustics_reflective = scene.cycles.caustics_refractive = False
    scene.render.use_persistent_data = True
    scene.render.resolution_x, scene.render.resolution_y = width, height
    scene.render.film_transparent = transparent
    scene.render.image_settings.file_format = "PNG"
    scene.render.image_settings.color_mode = "RGBA" if transparent else "RGB"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium High Contrast"
    return scene


def world(hdri, strength, rotation=0.0):
    scene = bpy.context.scene
    scene.world = bpy.data.worlds.new("world")
    scene.world.use_nodes = True
    nodes, links = scene.world.node_tree.nodes, scene.world.node_tree.links
    env = nodes.new("ShaderNodeTexEnvironment")
    env.image = bpy.data.images.load(hdri)
    mapping, coord = nodes.new("ShaderNodeMapping"), nodes.new("ShaderNodeTexCoord")
    mapping.inputs["Rotation"].default_value[2] = rotation
    links.new(coord.outputs["Generated"], mapping.inputs["Vector"])
    links.new(mapping.outputs["Vector"], env.inputs["Vector"])
    links.new(env.outputs["Color"], nodes["Background"].inputs["Color"])
    nodes["Background"].inputs["Strength"].default_value = strength


def area_light(location, target, size, power, color=(1, 1, 1), size_y=None):
    light = bpy.data.lights.new("area", "AREA")
    light.energy, light.size, light.color = power, size, color
    if size_y:
        light.shape, light.size_y = "RECTANGLE", size_y
    obj = bpy.data.objects.new("area", light)
    bpy.context.scene.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = (Vector(target) - Vector(location)).to_track_quat("-Z", "Y").to_euler()
    return obj


def camera(location, target, lens, fstop=None, focus=None):
    cam = bpy.data.cameras.new("camera")
    cam.lens = lens
    obj = bpy.data.objects.new("camera", cam)
    bpy.context.scene.collection.objects.link(obj)
    bpy.context.scene.camera = obj
    aim(obj, location, target)
    if fstop:
        cam.dof.use_dof, cam.dof.aperture_fstop = True, fstop
        cam.dof.focus_distance = (Vector(focus or target) - Vector(location)).length
    return obj


def aim(obj, location, target):
    obj.location = location
    obj.rotation_euler = (Vector(target) - Vector(location)).to_track_quat("-Z", "Y").to_euler()


def render(path):
    bpy.context.scene.render.filepath = str(path)
    bpy.ops.render.render(write_still=True)
