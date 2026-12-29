"""Volt - original chrome engineer robot, drawn with cairo.
draw_robot(ctx, cx, cy, s, t, mouth, blink, gauge, arm) - (cx,cy) = neck base, s = scale (1.0 ~ 700px tall)
"""
import json
import math
import os
from pathlib import Path

import cairocffi as cairo
import numpy as np
import soundfile as sf

AMBER = (1.0, 0.76, 0.18)
CYAN = (0.33, 0.9, 1.0)


def rrect(c, x, y, w, h, r):
    c.new_sub_path()
    c.arc(x + w - r, y + r, r, -math.pi / 2, 0)
    c.arc(x + w - r, y + h - r, r, 0, math.pi / 2)
    c.arc(x + r, y + h - r, r, math.pi / 2, math.pi)
    c.arc(x + r, y + r, r, math.pi, 3 * math.pi / 2)
    c.close_path()


def chrome(c, x0, y0, x1, y1, dark=0.0):
    g = cairo.LinearGradient(x0, y0, x1, y1)
    k = 1 - dark
    stops = [(0, .93), (.22, .62), (.42, .97), (.55, .48), (.78, .80), (1, .38)]
    for p, v in stops:
        g.add_color_stop_rgb(p, v * k * .95, v * k * .97, v * k)
    return g


def glow(c, x, y, r, col, a=0.6):
    g = cairo.RadialGradient(x, y, 0, x, y, r)
    g.add_color_stop_rgba(0, col[0], col[1], col[2], a)
    g.add_color_stop_rgba(1, col[0], col[1], col[2], 0)
    c.set_source(g)
    c.arc(x, y, r, 0, 2 * math.pi)
    c.fill()


def arm_shape(c, sx, sy, ang1, ang2, s, side):
    """upper arm from shoulder at angle ang1 (radians from down), forearm ang2"""
    L1, L2 = 150 * s, 135 * s
    ex = sx + math.sin(ang1) * L1 * side
    ey = sy + math.cos(ang1) * L1
    hx = ex + math.sin(ang2) * L2 * side
    hy = ey + math.cos(ang2) * L2
    for (ax, ay, bx, by, w) in [(sx, sy, ex, ey, 44 * s), (ex, ey, hx, hy, 38 * s)]:
        c.set_line_cap(cairo.LINE_CAP_ROUND)
        c.set_line_width(w + 6 * s)
        c.set_source_rgb(.12, .13, .16)
        c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
        c.set_line_width(w)
        c.set_source(chrome(c, ax - w, ay, ax + w, ay))
        c.move_to(ax, ay); c.line_to(bx, by); c.stroke()
    # elbow joint
    for (jx, jy, r) in [(sx, sy, 36 * s), (ex, ey, 26 * s)]:
        c.arc(jx, jy, r, 0, 2 * math.pi)
        c.set_source(chrome(c, jx - r, jy - r, jx + r, jy + r, .15)); c.fill()
        c.arc(jx, jy, r * .38, 0, 2 * math.pi)
        c.set_source_rgb(*AMBER); c.fill()
    # hand: three fingers
    c.set_line_cap(cairo.LINE_CAP_ROUND)
    for k in (-1, 0, 1):
        a = ang2 + k * .35
        fx = hx + math.sin(a) * 40 * s * side
        fy = hy + math.cos(a) * 40 * s
        c.set_line_width(15 * s); c.set_source_rgb(.15, .16, .19)
        c.move_to(hx, hy); c.line_to(fx, fy); c.stroke()
        c.set_line_width(10 * s); c.set_source_rgb(.8, .82, .86)
        c.move_to(hx, hy); c.line_to(fx, fy); c.stroke()
    c.arc(hx, hy, 22 * s, 0, 2 * math.pi)
    c.set_source(chrome(c, hx - 22 * s, hy - 22 * s, hx + 22 * s, hy + 22 * s)); c.fill()
    return hx, hy


def draw_robot(c, cx, cy, s=1.0, t=0.0, mouth=0.0, blink=0.0, gauge=0.8,
               arm=0.0, look=0.0):
    bob = math.sin(t * 2.1) * 6 * s
    tilt = math.sin(t * 0.9) * 0.025 + look * 0.06
    # ---------- shadow
    c.save()
    c.translate(cx, cy + 405 * s); c.scale(1, .18)
    g = cairo.RadialGradient(0, 0, 0, 0, 0, 260 * s)
    g.add_color_stop_rgba(0, 0, 0, 0, .55); g.add_color_stop_rgba(1, 0, 0, 0, 0)
    c.set_source(g); c.arc(0, 0, 260 * s, 0, 2 * math.pi); c.fill()
    c.restore()

    # ---------- torso
    tx, ty, tw, th = cx - 175 * s, cy + 40 * s + bob * .5, 350 * s, 330 * s
    # arms behind torso edges
    sxL, sxR, sy = cx - 190 * s, cx + 190 * s, cy + 90 * s + bob * .5
    arm_shape(c, sxL, sy, 0.18, 0.05, s, -1)
    # right arm: arm param 0=down, 1=raised pointing/waving
    a1 = 0.18 + arm * 2.0
    a2 = 0.05 + arm * (2.6 + math.sin(t * 7) * .25 * arm)
    rr = 70 * s
    rrect(c, tx, ty, tw, th, rr)
    c.set_source_rgb(.10, .11, .14); c.fill()
    rrect(c, tx + 6 * s, ty + 6 * s, tw - 12 * s, th - 12 * s, rr - 6 * s)
    c.set_source(chrome(c, tx, ty, tx + tw, ty + th)); c.fill()
    # chest panel
    px, py, pw, ph = cx - 110 * s, ty + 60 * s, 220 * s, 170 * s
    rrect(c, px, py, pw, ph, 26 * s)
    c.set_source_rgb(.05, .07, .10); c.fill()
    rrect(c, px, py, pw, ph, 26 * s)
    c.set_line_width(4 * s); c.set_source_rgb(.25, .27, .32); c.stroke()
    # battery gauge on chest
    bx, by, bw, bh = cx - 70 * s, py + 34 * s, 130 * s, 66 * s
    rrect(c, bx, by, bw, bh, 10 * s)
    c.set_line_width(5 * s); c.set_source_rgb(*AMBER); c.stroke()
    c.rectangle(bx + bw, by + bh * .3, 10 * s, bh * .4); c.set_source_rgb(*AMBER); c.fill()
    n = 5
    lit = gauge * n
    for i in range(n):
        f = max(0.0, min(1.0, lit - i))
        if f <= 0: continue
        segw = (bw - 20 * s) / n
        c.rectangle(bx + 10 * s + i * segw + 2 * s, by + 10 * s, (segw - 4 * s) * f, bh - 20 * s)
        col = (0.3, 1.0, 0.55) if gauge > .35 else (1.0, .4, .3)
        c.set_source_rgb(*col); c.fill()
    # small LEDs
    for i in range(4):
        on = (int(t * 3) + i) % 4 == 0
        c.arc(px + 50 * s + i * 40 * s, py + ph - 32 * s, 7 * s, 0, 2 * math.pi)
        c.set_source_rgb(*(CYAN if on else (.15, .3, .35))); c.fill()
    # bolts
    for (bx2, by2) in [(tx + 40 * s, ty + 40 * s), (tx + tw - 40 * s, ty + 40 * s),
                       (tx + 40 * s, ty + th - 40 * s), (tx + tw - 40 * s, ty + th - 40 * s)]:
        c.arc(bx2, by2, 8 * s, 0, 2 * math.pi); c.set_source_rgb(.35, .37, .42); c.fill()

    hx, hy = arm_shape(c, sxR, sy, a1, a2, s, 1)

    # ---------- neck
    nx, ny = cx, cy + bob
    for i in range(3):
        rrect(c, nx - (52 - i * 4) * s, ny - 10 * s + i * 18 * s, (104 - i * 8) * s, 20 * s, 8 * s)
        c.set_source(chrome(c, nx - 60 * s, 0, nx + 60 * s, 0, .2)); c.fill()

    # ---------- head
    c.save()
    c.translate(nx, ny - 20 * s)
    c.rotate(tilt)
    hw, hh = 330 * s, 280 * s
    # antenna
    c.set_line_width(8 * s); c.set_source_rgb(.55, .57, .62)
    c.move_to(0, -hh); c.line_to(0, -hh - 60 * s); c.stroke()
    pulse = .5 + .5 * math.sin(t * 4)
    glow(c, 0, -hh - 70 * s, 50 * s, AMBER, .35 + .3 * pulse)
    c.arc(0, -hh - 70 * s, 16 * s, 0, 2 * math.pi); c.set_source_rgb(*AMBER); c.fill()
    for k in range(8):  # sun rays
        a = k * math.pi / 4 + t * .5
        c.set_line_width(4 * s)
        c.move_to(math.cos(a) * 22 * s, -hh - 70 * s + math.sin(a) * 22 * s)
        c.line_to(math.cos(a) * 32 * s, -hh - 70 * s + math.sin(a) * 32 * s)
        c.stroke()
    # ear pods
    for side in (-1, 1):
        ex = side * (hw / 2 + 8 * s)
        rrect(c, ex - 26 * s, -hh * .62, 52 * s, 110 * s, 22 * s)
        c.set_source(chrome(c, ex - 30 * s, 0, ex + 30 * s, 0, .25)); c.fill()
        c.rectangle(ex - 6 * s, -hh * .55, 12 * s, 80 * s); c.set_source_rgb(*CYAN); c.fill()
    # skull shell
    rrect(c, -hw / 2 - 6 * s, -hh - 6 * s, hw + 12 * s, hh + 12 * s, 110 * s)
    c.set_source_rgb(.09, .10, .13); c.fill()
    rrect(c, -hw / 2, -hh, hw, hh, 104 * s)
    c.set_source(chrome(c, -hw / 2, -hh, hw / 2, 0)); c.fill()
    # top highlight
    c.save()
    rrect(c, -hw / 2, -hh, hw, hh, 104 * s); c.clip()
    g = cairo.LinearGradient(0, -hh, 0, -hh * .5)
    g.add_color_stop_rgba(0, 1, 1, 1, .55); g.add_color_stop_rgba(1, 1, 1, 1, 0)
    c.set_source(g); c.rectangle(-hw, -hh, 2 * hw, hh * .5); c.fill()
    c.restore()
    # face screen
    fw, fh = 270 * s, 190 * s
    fy = -hh + 62 * s
    rrect(c, -fw / 2, fy, fw, fh, 70 * s)
    c.set_source_rgb(.03, .04, .07); c.fill()
    # eyes (behind glasses)
    ex_off = look * 14 * s
    eh = 1 - blink
    for side in (-1, 1):
        exx = side * 62 * s + ex_off
        eyy = fy + 68 * s
        glow(c, exx, eyy, 48 * s, AMBER, .55)
        c.save(); c.translate(exx, eyy); c.scale(1, max(.06, eh))
        c.arc(0, 0, 19 * s, 0, 2 * math.pi); c.set_source_rgb(1, .93, .62); c.fill()
        c.restore()
    # glasses: amber tinted rectangles with chrome rim
    for side in (-1, 1):
        gx = side * 62 * s - 52 * s
        rrect(c, gx, fy + 38 * s, 104 * s, 62 * s, 16 * s)
        c.set_source_rgba(1.0, .80, .10, .42); c.fill_preserve()
        c.set_line_width(7 * s); c.set_source_rgb(.88, .9, .94); c.stroke()
        # glare
        c.move_to(gx + 14 * s, fy + 50 * s); c.line_to(gx + 40 * s, fy + 50 * s)
        c.set_line_width(4 * s); c.set_source_rgba(1, 1, 1, .7); c.stroke()
    c.set_line_width(7 * s); c.set_source_rgb(.88, .9, .94)
    c.move_to(-10 * s, fy + 62 * s); c.line_to(10 * s, fy + 62 * s); c.stroke()
    # LED mouth (equalizer bars)
    my = fy + 145 * s
    nb = 9
    for i in range(nb):
        x = (i - (nb - 1) / 2) * 17 * s
        prof = math.cos((i - (nb - 1) / 2) / nb * math.pi) ** 1.5
        jitter = .7 + .3 * math.sin(t * 23 + i * 1.7)
        h = (5 + 50 * mouth * prof * jitter) * s
        rrect(c, x - 5 * s, my - h / 2, 10 * s, h, 4 * s)
        c.set_source_rgb(*CYAN); c.fill()
    c.restore()


def envelope(path, frames, fps=30):
    """Loudness of the narration per video frame, 0…1. It moves the mouth."""
    audio, rate = sf.read(path)
    hop = rate / fps
    out = np.zeros(frames)
    for i in range(frames):
        part = audio[int(i * hop):int((i + 1) * hop)]
        out[i] = np.sqrt(np.mean(part ** 2)) if len(part) else 0
    out = np.clip(out / (np.percentile(out[out > 0], 90) + 1e-9), 0, 1)
    return np.convolve(out, np.ones(3) / 3, 'same')


def smooth(t, a, b):
    k = min(max((t - a) / (b - a), 0), 1)
    return k * k * (3 - 2 * k)


def render_scene(build, name, duration, w=850, h=930):
    """Transparent PNG per frame: BUILD/robot/<scene>/0000.png"""
    frames = round(duration * 30)
    mouth = envelope(build / 'audio' / f'c_{name}.wav', frames)
    folder = build / 'robot' / name
    folder.mkdir(parents=True, exist_ok=True)
    for i in range(frames):
        t = i / 30
        surface = cairo.ImageSurface(cairo.FORMAT_ARGB32, w, h)
        wave = smooth(t, .6, 1.4) * (1 - smooth(t, 5.5, 6.5)) if name == 'title' else 0
        draw_robot(cairo.Context(surface), w / 2, h * .42, .86, t, float(mouth[i]),
                   blink=1.0 if t % 3.4 > 3.28 else 0.0, gauge=.95, arm=wave, look=.5 if name == 'title' else -.6)
        surface.write_to_png(str(folder / f'{i:04d}.png'))


if __name__ == '__main__':
    BUILD = Path(os.environ.get('VIDEO_BUILD', Path(__file__).resolve().parents[2] / 'build'))
    for scene in json.loads((BUILD / 'timing.json').read_text()):
        if scene['name'] in ('title', 'skills'):
            render_scene(BUILD, scene['name'], scene['dur'])
