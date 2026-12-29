"""Scroll sequence: the battery opens layer by layer. Also exports the screen position of every callout.

python exploded.py OUT_DIR HDRI [--frames 48] [--size 1000] [--samples 48] [--only 0,20,47]
"""
import argparse
import json
import math
from pathlib import Path

import bpy
from bpy_extras.object_utils import world_to_camera_view
from mathutils import Vector
from pack import PACK_X, PACK_Y, build
from parts import aim, area_light, camera, material, render, reset, world

# layer -> (height when opened, moment it starts to move)
OPEN = {"tray": (-2.75, 0.10), "cooling": (-1.6, 0.18), "nickel_low": (-0.95, 0.26), "fr4_low": (-0.68, 0.26),
        "holder_low": (-0.4, 0.30), "cells": (0, 0), "holder_top": (0.5, 0.30), "fr4_top": (0.92, 0.26),
        "nickel_top": (1.36, 0.22), "copper": (1.85, 0.18), "bms": (2.75, 0.10), "lid": (4.5, 0.0)}
ANCHORS = {"lid": (-PACK_X / 2, -PACK_Y / 2, 1.4), "bms": (-0.95, -0.7, 1.17), "copper": (-3.0, -1.6, 0.93),
           "nickel_top": (-3.0, -PACK_Y / 2, 0.92), "cells": (-PACK_X / 2, -PACK_Y / 2, 0.55),
           "cooling": (-PACK_X / 2, -PACK_Y / 2, 0.15), "tray": (-PACK_X / 2 - 0.1, -PACK_Y / 2 - 0.1, 0.3)}


def ease(x):
    x = min(max(x, 0), 1)
    return x * x * x * (x * (x * 6 - 15) + 10)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("out", type=Path)
    parser.add_argument("hdri")
    parser.add_argument("--frames", type=int, default=48)
    parser.add_argument("--size", type=int, default=1000)
    parser.add_argument("--samples", type=int, default=48)
    parser.add_argument("--only")
    args = parser.parse_args()
    args.out.mkdir(parents=True, exist_ok=True)

    scene = reset(args.size, args.size, args.samples, transparent=True)
    layers, _ = build()
    world(args.hdri, 0.42, 2.2)
    area_light((-4, -5, 15), (0, 0, 0.5), 13, 850)
    area_light((11, -3, 8), (0, 0, 1), 10, 190, (1, 0.9, 0.8))
    area_light((-3, 21, 8), (0, 0, 2), 40, 2600, (1, 0.99, 0.97), 17)  # card that the flat metal reflects
    area_light((-9, 8, 6), (0, 0, 1), 6, 380, (0.82, 0.92, 1), 3)
    bpy.ops.mesh.primitive_plane_add(size=80, location=(0, 0, -0.06))
    floor = bpy.context.object
    floor.is_shadow_catcher = True
    floor.data.materials.append(material("floor", "#e8ebec", 0.6))
    cam = camera((0, 0, 0), (0, 0, 1), 72)

    track = []
    wanted = range(args.frames) if not args.only else [int(i) for i in args.only.split(",")]
    for frame in range(args.frames):
        t = frame / (args.frames - 1)
        for name, (height, start) in OPEN.items():
            layers[name].location.z = height * ease((t - start) / 0.62)
        opened = ease(t / 0.85)
        floor.location.z = -0.06 + OPEN["tray"][0] * ease((t - OPEN["tray"][1]) / 0.62)
        angle = math.radians(-122 + 34 * ease(t))
        lift, distance = math.radians(27 - 3 * opened), 20.5 + 7.2 * opened
        target = Vector((0, 0, 0.7 + 0.75 * opened))
        aim(cam, target + distance * Vector((math.cos(angle) * math.cos(lift), math.sin(angle) * math.cos(lift), math.sin(lift))), target)
        bpy.context.view_layer.update()
        points = {}
        for name, point in ANCHORS.items():
            p = world_to_camera_view(scene, cam, Vector(point) + Vector((0, 0, layers[name].location.z)))
            points[name] = [round(p.x, 4), round(1 - p.y, 4)]
        track.append(points)
        path = args.out / f"{frame:03d}.png"
        if frame in wanted and not path.exists():
            render(path)
            print("frame", frame, flush=True)
    (args.out / "anchors.json").write_text(json.dumps(track))


if __name__ == "__main__":
    main()
