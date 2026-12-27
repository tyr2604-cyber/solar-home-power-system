import io, json, math, subprocess, sys, os, random
import numpy as np, soundfile as sf
import cairocffi as cairo
from PIL import Image
sys.path.insert(0, os.path.dirname(__file__))
from robot import draw_robot, rrect, glow

W, H, FPS = 1920, 1080, 30
ROOT = os.environ.get('VIDEO_BUILD', os.path.join(os.path.dirname(os.path.abspath(__file__)), 'build'))
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
BG = (0.043, 0.071, 0.125)
PANEL = (0.075, 0.106, 0.18)
INK = (0.90, 0.93, 0.97)
MUTED = (0.54, 0.59, 0.68)
AMBER = (0.96, 0.72, 0.18)
CYAN = (0.33, 0.9, 1.0)
GREEN = (0.30, 1.0, 0.55)
RED = (1.0, 0.35, 0.30)
FONT = 'Inter'
CREATOR = 'tyr2604-cyber'
REPO_URL = f'github.com/{CREATOR}/solar-home-power-system'


def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)


def eout(x):
    x = min(max(x, 0.0), 1.0)
    return 1 - (1 - x) ** 3


def ramp(t, a, b):
    return ease((t - a) / max(b - a, 1e-6))


def credit(c, x, y, size, a, align='left'):
    """'Created by <creator>' on one line, the name in bold amber"""
    lead = 'Created by '
    w1 = text_w(c, lead, size)
    if align == 'center': x -= (w1 + text_w(c, CREATOR, size, True)) / 2
    text(c, lead, x, y, size, INK, a=a)
    text(c, CREATOR, x + w1, y, size, AMBER, True, a=a)


def rgba(c, col, a=1.0):
    c.set_source_rgba(col[0], col[1], col[2], a)


def text(c, s, x, y, size, col=INK, bold=False, align='left', a=1.0, mono=False):
    if a <= 0: return 0
    c.select_font_face('DejaVu Sans Mono' if mono else FONT, cairo.FONT_SLANT_NORMAL,
                       cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    ext = c.text_extents(s)
    w = ext[4]
    if align == 'center': x -= w / 2
    elif align == 'right': x -= w
    rgba(c, col, a)
    c.move_to(x, y)
    c.show_text(s)
    return w


def text_w(c, s, size, bold=False):
    c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD if bold else cairo.FONT_WEIGHT_NORMAL)
    c.set_font_size(size)
    return c.text_extents(s)[4]


def load_img(path, maxw=None):
    im = Image.open(path).convert('RGBA')
    if maxw and im.width > maxw:
        im = im.resize((maxw, int(im.height * maxw / im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, 'PNG'); b.seek(0)
    return cairo.ImageSurface.create_from_png(b)


def make_bg():
    s = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(s)
    g = cairo.RadialGradient(W * .5, H * .38, 100, W * .5, H * .5, W * .75)
    g.add_color_stop_rgb(0, .07, .11, .19)
    g.add_color_stop_rgb(1, .02, .035, .07)
    c.set_source(g); c.paint()
    c.set_line_width(1)
    for x in range(0, W, 60):
        rgba(c, (1, 1, 1), .025); c.move_to(x + .5, 0); c.line_to(x + .5, H); c.stroke()
    for y in range(0, H, 60):
        rgba(c, (1, 1, 1), .025); c.move_to(0, y + .5); c.line_to(W, y + .5); c.stroke()
    return s


BGS = make_bg()
IMG = {
    'layout': load_img(f'{REPO}/docs/assets/img/pack-layout.jpg'),
    'modules': load_img(f'{REPO}/docs/assets/img/modules-welded.jpg'),
    'copper': load_img(f'{REPO}/docs/assets/img/copper-strip.jpg'),
    'pouch': load_img(f'{REPO}/docs/assets/img/pouch-cells.jpg'),
    'panels': load_img(f'{REPO}/docs/assets/img/panels.jpg'),
    'invA': load_img(f'{REPO}/docs/assets/img/inverter-a.jpg'),
    'invB': load_img(f'{REPO}/docs/assets/img/inverter-b.jpg'),
    'invC': load_img(f'{REPO}/docs/assets/img/inverter-c.jpg'),
    'sched': load_img(f'{REPO}/docs/assets/img/chart-schedule.png', 1500),
    'auton': load_img(f'{REPO}/docs/assets/img/chart-autonomy.png', 1100),
}


def blit(c, surf, x, y, w=None, a=1.0, radius=0):
    sw, sh = surf.get_width(), surf.get_height()
    sc = (w / sw) if w else 1.0
    c.save()
    if radius:
        rrect(c, x, y, sw * sc, sh * sc, radius); c.clip()
    c.translate(x, y); c.scale(sc, sc)
    c.set_source_surface(surf, 0, 0)
    c.get_source().set_filter(cairo.FILTER_GOOD)
    c.paint_with_alpha(a)
    c.restore()
    return sw * sc, sh * sc


def cover(c, surf, x, y, w, h, zoom=1.0, a=1.0, r=24, fx=.5, fy=.5, border=True):
    """draw surf to fill the box (object-fit: cover), zoomed around (fx, fy)"""
    if a <= 0: return
    sw, sh = surf.get_width(), surf.get_height()
    sc = max(w / sw, h / sh) * zoom
    c.save(); rrect(c, x, y, w, h, r); c.clip()
    c.translate(x + w / 2, y + h / 2); c.scale(sc, sc)
    c.translate(-sw * fx, -sh * fy)
    c.set_source_surface(surf, 0, 0); c.get_source().set_filter(cairo.FILTER_GOOD); c.paint_with_alpha(a)
    c.restore()
    if border:
        rrect(c, x, y, w, h, r); c.set_line_width(2); rgba(c, (1, 1, 1), .12 * a); c.stroke()


def marker(c, x, y, t, a, col=AMBER):
    if a <= 0: return
    c.arc(x, y, 11, 0, 2 * math.pi); rgba(c, col, a); c.fill()
    c.arc(x, y, 20 + 6 * math.sin(t * 5), 0, 2 * math.pi); c.set_line_width(3); rgba(c, col, .6 * a); c.stroke()


def panel(c, x, y, w, h, a=1.0, r=22, border=None):
    rrect(c, x, y, w, h, r); rgba(c, PANEL, .92 * a); c.fill()
    rrect(c, x, y, w, h, r); c.set_line_width(2); rgba(c, border or (1, 1, 1), (.35 if border else .08) * a); c.stroke()


def label(c, idx, title, t):
    a = ramp(t, .1, .6)
    text(c, f'{idx:02d}', 90, 112, 22, AMBER, True, a=a)
    text(c, title.upper(), 132, 112, 22, MUTED, True, a=a)
    c.set_line_width(2); rgba(c, AMBER, a)
    c.move_to(90, 128); c.line_to(90 + 220 * eout((t - .1) / .8), 128); c.stroke()


def heading(c, s, t, y=210, x=90, size=64, delay=0.2):
    a = ramp(t, delay, delay + .5)
    text(c, s, x, y + 20 * (1 - a), size, INK, True, a=a)


def bullet(c, s, x, y, t, start, size=34, col=INK, dot=AMBER):
    a = ramp(t, start, start + .45)
    if a <= 0: return
    c.arc(x, y - size * .33, 7, 0, 2 * math.pi); rgba(c, dot, a); c.fill()
    text(c, s, x + 26 + 18 * (1 - a), y, size, col, a=a)


def arrow(c, pts, prog, col=CYAN, w=4, a=1.0, t=0.0, dots=True):
    """polyline revealed by prog, with moving flow dots."""
    segs = list(zip(pts, pts[1:]))
    L = [math.dist(p, q) for p, q in segs]
    tot = sum(L); show = tot * prog
    c.set_line_width(w); c.set_line_cap(cairo.LINE_CAP_ROUND); rgba(c, col, .55 * a)
    acc = 0
    c.move_to(*pts[0])
    for (p, q), l in zip(segs, L):
        if acc + l <= show:
            c.line_to(*q)
        else:
            f = (show - acc) / l if l else 0
            c.line_to(p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f); break
        acc += l
    c.stroke()
    if dots and prog >= 1:
        for k in range(int(tot // 70) + 1):
            d = (t * 140 + k * 70) % tot
            acc = 0
            for (p, q), l in zip(segs, L):
                if acc + l >= d:
                    f = (d - acc) / l
                    x, y = p[0] + (q[0] - p[0]) * f, p[1] + (q[1] - p[1]) * f
                    c.arc(x, y, 5, 0, 2 * math.pi); rgba(c, col, a); c.fill(); break
                acc += l


def node(c, x, y, w, h, title, sub, col, a, icon=None):
    if a <= 0: return
    c.save(); c.translate(x + w / 2, y + h / 2); s = .9 + .1 * a; c.scale(s, s); c.translate(-(x + w / 2), -(y + h / 2))
    panel(c, x, y, w, h, a, 20, col)
    glow(c, x + 46, y + h / 2, 40, col, .25 * a)
    c.arc(x + 46, y + h / 2, 14, 0, 2 * math.pi); rgba(c, col, a); c.fill()
    text(c, title, x + 80, y + h / 2 - 4, 30, INK, True, a=a)
    text(c, sub, x + 80, y + h / 2 + 30, 21, MUTED, a=a)
    c.restore()


# ------------------------------------------------------------------ scenes
def sc_hook(c, t, D, m):
    # house with windows, power cut, then restored by battery
    cut = 2.0; back = 5.5
    lit = 1.0 if t < cut else (0.0 if t < back else ramp(t, back, back + .5))
    if cut <= t < cut + .4: lit = 1.0 if int(t * 20) % 2 == 0 else .2
    hx, hy = W / 2 - 260, 330
    # house
    c.move_to(hx - 30, hy + 130); c.line_to(hx + 260, hy - 60); c.line_to(hx + 550, hy + 130); c.close_path()
    rgba(c, (.12, .16, .25)); c.fill()
    c.rectangle(hx, hy + 130, 520, 330); rgba(c, (.10, .14, .22)); c.fill()
    for i in range(3):
        for j in range(2):
            wx, wy = hx + 50 + i * 160, hy + 170 + j * 140
            if lit > 0:
                glow(c, wx + 50, wy + 45, 120, AMBER, .25 * lit)
            c.rectangle(wx, wy, 100, 90)
            c.set_source_rgb(.05 + .9 * lit * .95, .07 + .7 * lit * .95, .12 + .2 * lit)
            c.fill()
    # status text
    if t < cut:
        text(c, 'GRID  ONLINE', W / 2, 920, 34, GREEN, True, 'center', a=ramp(t, .3, .8))
    elif t < back:
        text(c, 'GRID  OUTAGE', W / 2, 920, 34, RED, True, 'center', a=1)
    else:
        text(c, 'BATTERY  ·  ~10 ms  ·  NO FLICKER', W / 2, 920, 34, AMBER, True, 'center', a=ramp(t, back, back + .4))
    # dim overlay during outage
    if cut <= t < back + .5:
        c.rectangle(0, 0, W, H); rgba(c, (0, 0, 0), .45 * (1 - lit)); c.fill()
    # robot peeks in at the end
    ra = ramp(t, D - 3.2, D - 2.2)
    if ra > 0:
        draw_robot(c, 1560, 560 + 300 * (1 - ra), .62, t, m, gauge=1.0, arm=.0)


def sc_title(c, t, D, m, arm=None, up=0, down=0):
    """title card; `up` / `down` move the title and the chips apart to make room for a play button (poster)"""
    ra = eout(t / .8)
    if arm is None: arm = ramp(t, .6, 1.4) * (1 - ramp(t, 5.5, 6.5))
    draw_robot(c, 440, 470 + 60 * (1 - ra), .86, t, m, gauge=.9, arm=arm, look=.5)
    a = ramp(t, .5, 1.1)
    text(c, 'HOME SOLAR', 840, 360 - up, 104, INK, True, a=a)
    text(c, 'POWER STATION', 840, 470 - up, 104, AMBER, True, a=ramp(t, .8, 1.4))
    credit(c, 844, 548 - up, 40, ramp(t, 4.3, 4.8))  # on "built from scratch"
    items = ['Solar PV', 'Grid-tied', 'Custom Li-ion battery', 'Python EMS']
    x = 844
    for i, s in enumerate(items):
        aa = ramp(t, [5.6, 6.6, 7.6, 8.9][i], [6.0, 7.0, 8.0, 9.3][i])
        w = text_w(c, s, 28) + 44
        rrect(c, x, 610 + down, w, 56, 28); rgba(c, AMBER if i == 3 else CYAN, .14 * aa); c.fill()
        rrect(c, x, 610 + down, w, 56, 28); c.set_line_width(2); rgba(c, AMBER if i == 3 else CYAN, .7 * aa); c.stroke()
        text(c, s, x + 22, 647 + down, 28, INK, a=aa)
        x += w + 16
    text(c, 'designed · built · installed in 3 homes', 844, 730 + down, 30, MUTED, a=ramp(t, 9.4, 10.0))


def sc_problem(c, t, D, m):
    label(c, 1, 'The problem', t)
    heading(c, 'Scheduled blackouts, every day', t)
    # day timeline
    x0, x1, y = 160, 1760, 470
    pat = [(0, 4), (8, 10), (14, 18), (21, 23)]
    rrect(c, x0, y, x1 - x0, 90, 16); rgba(c, (.2, .08, .1)); c.fill()
    for i, (s, e) in enumerate(pat):
        a = ramp(t, 1 + i * .6, 1.5 + i * .6)
        xa = x0 + (x1 - x0) * s / 24; xb = x0 + (x1 - x0) * e / 24
        c.rectangle(xa, y, (xb - xa) * a, 90); rgba(c, (.12, .45, .28)); c.fill()
        text(c, f'{e - s} h', (xa + xb) / 2, y + 56, 30, INK, True, 'center', a=a)
    for h in range(0, 25, 4):
        xx = x0 + (x1 - x0) * h / 24
        text(c, f'{h:02d}:00', xx, y + 130, 22, MUTED, align='center', a=ramp(t, .8, 1.3))
    cur = x0 + (x1 - x0) * ((t * 1.6) % 24) / 24
    c.set_line_width(3); rgba(c, AMBER, ramp(t, 3, 3.5)); c.move_to(cur, y - 20); c.line_to(cur, y + 110); c.stroke()
    text(c, 'grid ON', x0, y - 30, 24, GREEN, True, a=ramp(t, 1, 1.5))
    text(c, 'outage', x0 + 150, y - 30, 24, RED, True, a=ramp(t, 1, 1.5))
    g = ramp(t, 9.8, 10.4)
    panel(c, 560, 700, 800, 120, g, 24, AMBER)
    text(c, 'Goal: an outage you never notice', 960, 775, 40, AMBER, True, 'center', a=g)


def sc_arch(c, t, D, m):
    label(c, 2, 'Architecture', t)
    heading(c, 'How the system is built', t)
    nodes = {
        'pv': (120, 300, 'Solar PV', '~1.8 kWp', AMBER, 2.1),
        'grid': (120, 560, 'Grid', 'scheduled windows', GREEN, 2.8),
        'inv': (760, 420, 'Hybrid inverter', '5 kW · pure sine', CYAN, 3.6),
        'bat': (760, 700, 'Li-ion battery', '14S · ~10 kWh · BMS', AMBER, 5.3),
        'home': (1400, 420, 'Home', 'all circuits', INK, 4.3),
        'ems': (1400, 700, 'Python EMS', 'forecast · control', (0.7, 0.55, 1.0), 10.2),
    }
    a_ = {k: ramp(t, v[5], v[5] + .5) for k, v in nodes.items()}
    links = [
        ('pv', [(520, 360), (640, 360), (640, 470), (760, 470)], 2.6, AMBER),
        ('grid', [(520, 620), (640, 620), (640, 510), (760, 510)], 3.3, GREEN),
        ('home', [(1160, 480), (1400, 480)], 4.6, CYAN),
        ('bat', [(960, 700), (960, 540)], 5.8, AMBER),
    ]
    for k, pts, st, col in links:
        arrow(c, pts, eout((t - st) / .8), col, 4, 1, t, dots=True)
    if t > 10.5:
        c.set_dash([10, 10])
        arrow(c, [(1400, 760), (1160, 760)], eout((t - 10.5) / .6), (0.7, 0.55, 1.0), 3, 1, t, dots=False)
        arrow(c, [(1600, 700), (1600, 540)], eout((t - 10.8) / .6), (0.7, 0.55, 1.0), 3, 1, t, dots=False)
        c.set_dash([])
    for k, (x, y, ti, sub, col, st) in nodes.items():
        node(c, x, y, 400, 120, ti, sub, col, a_[k])
    # switchover callout
    s = ramp(t, 13.3, 13.9)
    if s > 0:
        panel(c, 560, 880, 800, 74, s, 20, CYAN)
        text(c, 'grid drop → battery in ~10 ms, clean sine wave', 960, 928, 30, INK, True, 'center', a=s)


def sc_inverter(c, t, D, m):
    label(c, 3, 'Inverter rework', t)
    heading(c, 'Full power down to an empty battery', t)
    # chart: output power vs battery voltage
    x0, y0, w, h = 160, 330, 1000, 520
    a = ramp(t, .6, 1.1)
    panel(c, x0 - 40, y0 - 40, w + 80, h + 120, a)
    def X(v): return x0 + (58.8 - v) / (58.8 - 42) * w
    def Y(p): return y0 + h - p / 5000 * h
    c.set_line_width(1)
    for v in (58, 54, 50, 46, 42):
        text(c, f'{v} V', X(v), y0 + h + 44, 22, MUTED, align='center', a=a)
    for p in (0, 2500, 5000):
        rgba(c, (1, 1, 1), .06 * a); c.move_to(x0, Y(p)); c.line_to(x0 + w, Y(p)); c.stroke()
        text(c, f'{p / 1000:.1f} kW', x0 - 14, Y(p) + 8, 20, MUTED, align='right', a=a)
    text(c, 'battery voltage  (full → empty)', x0 + w / 2, y0 + h + 84, 22, MUTED, align='center', a=a)
    # stock curve
    pr = eout((t - 1.5) / 2.0)
    def stock(v): return 5000 if v >= 48 else max(0, 5000 * (v - 44) / 4)
    def mod(v): return 5000 if v >= 42.6 else 5000 * (v - 42) / .6
    for fn, col, st in ((stock, RED, 3.3), (mod, GREEN, 6.0)):
        pr = eout((t - st) / 2.0)
        if pr <= 0: continue
        c.set_line_width(5); rgba(c, col)
        n = int(200 * pr)
        for i in range(n + 1):
            v = 58.8 - (58.8 - 42) * i / 200
            (c.move_to if i == 0 else c.line_to)(X(v), Y(fn(v)))
        c.stroke()
    text(c, 'stock: derates from 48 V', 1220, 470, 30, RED, True, a=ramp(t, 4.5, 5))
    text(c, 'reworked: full power to 42 V', 1220, 540, 30, GREEN, True, a=ramp(t, 7.5, 8))
    bullet(c, 'voltage sense & cut-off re-tuned', 1230, 650, t, 9.3, 28)
    bullet(c, 'BMS now owns the limits', 1230, 710, t, 11.0, 28)
    bullet(c, 'no artificial power loss', 1230, 770, t, 13.3, 28)


def mosfet(c, x, y, col, a):
    rrect(c, x, y, 60, 70, 6); rgba(c, col, a); c.fill()
    for k in range(3):
        c.rectangle(x + 8 + k * 18, y + 70, 8, 22); rgba(c, (.75, .75, .78), a); c.fill()


def sc_bms(c, t, D, m):
    label(c, 4, 'BMS upgrade', t)
    heading(c, 'Stronger MOSFETs, more current', t)
    a = ramp(t, .5, 1)
    bx, by = 200, 330
    rrect(c, bx, by, 900, 460, 24); rgba(c, (.05, .25, .16), a); c.fill()
    rrect(c, bx, by, 900, 460, 24); c.set_line_width(3); rgba(c, (.2, .6, .4), a); c.stroke()
    for i in range(40):  # traces
        rgba(c, (.2, .55, .35), .35 * a); c.set_line_width(3)
        yy = by + 40 + i * 10
        c.move_to(bx + 40, yy); c.line_to(bx + 160, yy); c.stroke()
    text(c, '14S SMART BMS', bx + 40, by + 440, 24, (.6, .9, .7), True, a=a)
    rrect(c, bx + 220, by + 50, 200, 140, 10); rgba(c, (.08, .08, .1), a); c.fill()
    text(c, 'MCU', bx + 320, by + 130, 28, MUTED, True, 'center', a=a)
    for i in range(8):
        x = bx + 230 + i * 80
        swap = ramp(t, 3.0 + i * .35, 3.4 + i * .35)
        y = by + 260 - 60 * math.sin(math.pi * swap) if 0 < swap < 1 else by + 260
        col = tuple(np.array((.12, .12, .14)) * (1 - swap) + np.array(AMBER) * .85 * swap)
        mosfet(c, x, y, col, a)
        if 0 < swap < 1:
            glow(c, x + 30, by + 350, 60, AMBER, .5 * math.sin(math.pi * swap))
    # current bars
    cx = 1250
    text(c, 'continuous current', cx, 400, 28, MUTED, a=ramp(t, 6.4, 6.8))
    for i, (lab, val, col, st) in enumerate((('stock', 100, MUTED, 6.6), ('upgraded', 150, AMBER, 7.4))):
        p = eout((t - st) / 1.0)
        y = 460 + i * 130
        text(c, lab, cx, y, 26, INK, a=p)
        rrect(c, cx, y + 20, 520 * val / 150 * p + 1, 50, 10); rgba(c, col, .9 * p); c.fill()
        text(c, f'≈{int(val * p)} A', cx + 520 * val / 150 * p + 16, y + 56, 28, INK, True, a=p)
    text(c, 'cooler under load', cx, 790, 30, GREEN, True, a=ramp(t, 8.5, 9))


def sc_v1(c, t, D, m):
    label(c, 5, 'Battery v1', t)
    heading(c, 'Generation 1 — cylindrical cells', t, size=56)
    a = ramp(t, .3, .9)
    # real photo of the parts laid out (957x969, ~square)
    x, y, w, h = 90, 270, 640, 648
    cover(c, IMG['layout'], x, y, w, h, zoom=1.0 + .05 * t / D, a=a)
    # markers placed on the real objects (relative to photo): cells, insulation boards, nickel plates
    pts = [('cells in holders', 2.6, (.17, .45)), ('insulation sheets', 5.5, (.50, .62)), ('nickel bus plates', 6.6, (.80, .62))]
    for s_, st, (fx, fy) in pts:
        marker(c, x + w * fx, y + h * fy, t, ramp(t, st, st + .4))
    for i, (s_, st, _) in enumerate(pts):
        bullet(c, s_, 820, 420 + i * 90, t, st, 36)
    bullet(c, '14 parallel groups → 14S, 42–58.8 V', 820, 690, t, 7.9, 32, MUTED, CYAN)


def sc_weld(c, t, D, m):
    label(c, 6, 'Assembly', t)
    heading(c, 'Spot welding & controlled soldering', t, size=56)
    a = ramp(t, .3, .8)
    # real result: 14 spot-welded modules
    cover(c, IMG['modules'], 90, 270, 900, 640, zoom=1.04 + .08 * t / D, a=a, fy=.45)
    # copper strip inset appears with "copper and nickel"
    ca = ramp(t, 2.7, 3.2)
    if ca > 0:
        c.save(); c.translate(0, 30 * (1 - ca))
        cover(c, IMG['copper'], 700, 560, 330, 330, a=ca, r=20)
        rrect(c, 700, 845, 330, 45, 0); rgba(c, (0, 0, 0), .55 * ca); c.fill()
        text(c, '0.30 mm copper strip', 865, 876, 22, INK, True, 'center', a=ca)
        c.restore()
    bullet(c, 'spot welding: no heat into the cell', 1100, 420, t, 0.6, 32)
    bullet(c, 'copper + nickel on high-current paths', 1100, 500, t, 2.7, 32)
    bullet(c, 'terminals soldered in short bursts', 1100, 580, t, 5.4, 32)
    s_ = ramp(t, 9.3, 9.8)
    panel(c, 1100, 650, 700, 110, s_, 20, RED)
    text(c, 'cell surface kept well below 60 °C', 1450, 718, 30, INK, True, 'center', a=s_)


def sc_v2(c, t, D, m):
    label(c, 7, 'Battery v2', t)
    heading(c, 'Generation 2 — LG pouch cells', t, size=56)
    a = ramp(t, .5, 1)
    text(c, 'v1  cylindrical', 330, 330, 28, MUTED, True, 'center', a=a)
    for i in range(6):
        for j in range(4):
            c.arc(170 + i * 64, 390 + j * 64, 28, 0, 2 * math.pi); rgba(c, (.35, .4, .5), a); c.fill()
    pa = ramp(t, 2.7, 3.3)
    text(c, 'v2  LG pouch (Li-polymer)', 900, 330, 28, AMBER, True, 'center', a=pa)
    c.save(); c.translate(0, 40 * (1 - pa))
    cover(c, IMG['pouch'], 720, 350, 360, 460, zoom=1.02 + .04 * t / D, a=pa, r=20)
    c.restore()
    rows = [('energy density', .62, .9), ('continuous current', .55, .92), ('heat under load', .8, .45), ('volume', .9, .55)]
    for i, (lab, v1, v2) in enumerate(rows):
        y = 660 + i * 62
        aa = ramp(t, 6 + i * .8, 6.5 + i * .8)
        text(c, lab, 110, y + 30, 26, INK, a=aa)
        rrect(c, 390, y + 8, 290 * v1 * aa + 1, 16, 8); rgba(c, MUTED, aa); c.fill()
        rrect(c, 390, y + 30, 290 * v2 * aa + 1, 16, 8); rgba(c, AMBER, aa); c.fill()
    text(c, 'grey = v1   amber = v2', 390, 640, 20, MUTED, a=ramp(t, 6, 6.5))
    bullet(c, 'same family as phone batteries', 1180, 450, t, 4.8, 30)
    bullet(c, 'high current for hours', 1180, 520, t, 7.8, 30)
    bullet(c, 'runs cooler than 18650 / 21700', 1180, 590, t, 9.9, 30)
    bullet(c, 'much smaller enclosure', 1180, 660, t, 12.1, 30)


CODE = [
    "def tick(self, s, dt):",
    "    avg = self.load.update(s.load_w, dt)",
    "    rt = runtime_hours(bat, s.soc, avg - s.pv_w)",
    "    if s.grid is GridState.ONLINE:",
    "        plan = plan_charge(bat, s.soc,",
    "                  s.hours_until_outage)",
    "        return Decision(plan.mode, ...)",
    "    gov = self.governor.step(s.soc, s.load_w, s.pv_w)",
    "    # never touch the 3-day reserve",
    "    return Decision(limit=gov.limit_w, ...)",
]


def sc_software(c, t, D, m):
    label(c, 8, 'Software', t)
    heading(c, 'The brain: a Python energy manager', t, size=56)
    a = ramp(t, .4, .9)
    panel(c, 90, 290, 900, 560, a)
    for i, col in enumerate((RED, AMBER, GREEN)):
        c.arc(130 + i * 30, 325, 9, 0, 2 * math.pi); rgba(c, col, a); c.fill()
    text(c, 'controller.py', 240, 334, 22, MUTED, a=a)
    chars = int(max(0, t - 1) * 38)
    shown = 0
    for i, line in enumerate(CODE):
        if shown >= chars: break
        part = line[:max(0, chars - shown)]
        shown += len(line)
        col = (0.7, 0.55, 1.0) if line.strip().startswith(('def', 'if', 'return')) else INK
        if line.strip().startswith('#'): col = GREEN
        text(c, part, 130, 400 + i * 44, 25, col, mono=True, a=a)
    # dashboard
    da = ramp(t, 3, 3.6)
    panel(c, 1050, 290, 780, 560, da)
    soc = .78 - .004 * t                     # slowly discharging at night
    load = 86 + 6 * math.sin(t * 2)          # essential circuits
    rt_h = (soc - .08) * 10360 * .93 / load  # same formula as estimator.runtime_hours
    cx, cy = 1250, 520
    c.set_line_width(26); rgba(c, (1, 1, 1), .08 * da); c.arc(cx, cy, 130, 0, 2 * math.pi); c.stroke()
    rgba(c, AMBER, da); c.arc(cx, cy, 130, -math.pi / 2, -math.pi / 2 + 2 * math.pi * soc * eout((t - 3) / 1.5)); c.stroke()
    text(c, f'{int(soc * 100 * eout((t - 3) / 1.5))}%', cx, cy + 22, 64, INK, True, 'center', a=da)
    text(c, 'state of charge', cx, cy + 190, 22, MUTED, align='center', a=da)
    stats = [('runtime', f'{int(rt_h // 24)} d {int(rt_h % 24)} h', AMBER), ('load', f'{int(load)} W', INK),
             ('solar', '0 W · night', MUTED), ('reserve', '72 h locked', CYAN)]
    for i, (k, v, col) in enumerate(stats):
        aa = ramp(t, 5 + i * 1.2, 5.5 + i * 1.2)
        text(c, k, 1460, 410 + i * 105, 22, MUTED, a=aa)
        text(c, v, 1460, 450 + i * 105, 40, col, True, a=aa)
    s = ramp(t, 10.9, 11.4)
    panel(c, 1050, 880, 780, 70, s, 18, CYAN)
    text(c, 'load spike → discharge capped, 3 days guaranteed', 1440, 926, 26, INK, True, 'center', a=s)


def sc_charging(c, t, D, m):
    label(c, 9, 'Smart charging', t)
    heading(c, 'It knows the outage schedule', t, size=56)
    a = ramp(t, .5, 1)
    w, h = IMG['sched'].get_width(), IMG['sched'].get_height()
    sc_ = 1100 / w
    rev = eout((t - .8) / 6)
    c.save(); c.rectangle(90, 290, 1100 * rev, h * sc_); c.clip()
    blit(c, IMG['sched'], 90, 290, 1100, a, 18)
    c.restore()
    cards = [('4 h window', 'BALANCED', 'moderate current · to 100 %', GREEN, 2.6),
             ('2 h window', 'FAST', 'max current · fans + liquid cooling · stop at 80 %', AMBER, 7.0)]
    for i, (k, mode, d, col, st) in enumerate(cards):
        aa = ramp(t, st, st + .5)
        y = 340 + i * 250
        panel(c, 1250, y, 590, 210, aa, 22, col)
        text(c, k, 1285, y + 55, 28, MUTED, True, a=aa)
        text(c, mode, 1285, y + 120, 56, col, True, a=aa)
        # wrap desc
        words = d.split(' '); line = ''; yy = y + 170
        for wd in words:
            if text_w(c, line + wd, 22) > 520:
                text(c, line, 1285, yy, 22, INK, a=aa); yy += 28; line = ''
            line += wd + ' '
        text(c, line, 1285, yy, 22, INK, a=aa)
    # fan icon spinning on fast card
    fa = ramp(t, 9.9, 10.4)
    if fa > 0:
        fx, fy = 1780, 670
        c.save(); c.translate(fx, fy); c.rotate(t * 12)
        for k in range(4):
            c.rotate(math.pi / 2); c.move_to(0, 0); c.curve_to(10, -10, 32, -8, 30, 6); c.close_path(); rgba(c, CYAN, fa); c.fill()
        c.restore()


def sc_solar(c, t, D, m):
    label(c, 10, 'Solar', t)
    heading(c, 'Daytime: the sun carries the load', t, size=56)
    a = ramp(t, .3, .9)
    sx, sy = 200, 400
    glow(c, sx, sy, 200, AMBER, .35 * a)
    c.arc(sx, sy, 62, 0, 2 * math.pi); rgba(c, AMBER, a); c.fill()
    for k in range(12):
        ang = k * math.pi / 6 + t * .4
        c.set_line_width(6); rgba(c, AMBER, a)
        c.move_to(sx + math.cos(ang) * 85, sy + math.sin(ang) * 85); c.line_to(sx + math.cos(ang) * 118, sy + math.sin(ang) * 118); c.stroke()
    cover(c, IMG['panels'], 340, 300, 600, 420, zoom=1.03 + .05 * t / D, a=a, r=22)
    arrow(c, [(960, 510), (1250, 510)], eout((t - 1.5) / .8), AMBER, 5, 1, t)
    bx, by = 1280, 410
    rrect(c, bx, by, 360, 200, 22); c.set_line_width(8); rgba(c, INK, a); c.stroke()
    c.rectangle(bx + 360, by + 70, 22, 60); rgba(c, INK, a); c.fill()
    fill = .45 + .45 * eout((t - 2) / 4)
    rrect(c, bx + 16, by + 16, (360 - 32) * fill, 168, 12); rgba(c, GREEN, a); c.fill()
    text(c, f'{int(fill * 100)}%', bx + 180, by + 120, 54, BG, True, 'center', a=a)
    text(c, 'stored energy saved for the night', 1460, 700, 28, MUTED, align='center', a=ramp(t, 4.6, 5.1))


def count(t, st, dur, val):
    return int(round(val * eout((t - st) / dur)))


def sc_results(c, t, D, m):
    label(c, 11, 'Results', t)
    heading(c, 'What it achieved', t, size=56)
    stats = [('5', 'days', 'autonomy, no charging', 0.4, AMBER),
             ('3', 'homes', 'my own · grandmother · family friend', 6.2, CYAN),
             ('5', 'inverters', 'reworked & sold to DIY builders', 12.4, GREEN)]
    for i, (v, u, d, st, col) in enumerate(stats):
        x = 110 + i * 590
        aa = ramp(t, st, st + .5)
        panel(c, x, 270, 540, 250, aa, 26, col)
        n = count(t, st, 1.2, int(v))
        text(c, str(n), x + 46, 420, 130, col, True, a=aa)
        text(c, u, x + 46 + text_w(c, str(n), 130, True) + 18, 420, 46, INK, True, a=aa)
        text(c, d, x + 46, 482, 24, MUTED, a=aa)
    # 0-6 s: simulated autonomy chart, then the three real installations
    ca = ramp(t, 2.0, 2.6) * (1 - ramp(t, 6.0, 6.6))
    if ca > 0:
        blit(c, IMG['auton'], 110, 560, 760, ca, 16)
        text(c, 'simulated: 4.9 days at ~75 W essential load', 900, 700, 26, MUTED, a=ca)
        text(c, 'with sun: practically unlimited', 900, 745, 26, GREEN, True, a=ca)
    for i, k in enumerate(('invC', 'invB', 'invA')):
        ia = ramp(t, 6.8 + i * .7, 7.3 + i * .7)
        if ia > 0:
            c.save(); c.translate(0, 30 * (1 - ia))
            cover(c, IMG[k], 110 + i * 590, 550, 540, 370, zoom=1.02, a=ia, r=20, fy=.42)
            c.restore()


def sc_skills(c, t, D, m):
    label(c, 12, 'Skills', t)
    heading(c, 'Engineering, end to end', t, size=56)
    skills = [('Power electronics', CYAN), ('Battery engineering', AMBER), ('Soldering & spot welding', RED),
              ('Python software', (0.7, 0.55, 1.0)), ('Designing for safety', GREEN)]
    starts = [0.35, 1.8, 3.24, 5.06, 6.4]
    for i, ((s, col), st) in enumerate(zip(skills, starts)):
        aa = eout((t - st) / .5)
        y = 330 + i * 110
        w = text_w(c, s, 46, True) + 80
        x = 300 + 120 * (1 - aa)
        rrect(c, x, y, w, 86, 43); rgba(c, col, .15 * aa); c.fill()
        rrect(c, x, y, w, 86, 43); c.set_line_width(3); rgba(c, col, .8 * aa); c.stroke()
        text(c, s, x + 40, y + 58, 46, INK, True, a=aa)
    draw_robot(c, 1500, 470, .7, t, m, gauge=1.0, arm=0.0, look=-.6)


def sc_outro(c, t, D, m):
    draw_robot(c, 960, 360, .7, t, m, gauge=1.0, arm=ramp(t, 4.5, 5.2), look=0)
    text(c, 'Thanks for watching', 960, 784, 64, INK, True, 'center', a=ramp(t, 4.6, 5.3))
    credit(c, 960, 850, 40, ramp(t, 4.9, 5.5), 'center')
    text(c, REPO_URL, 960, 908, 30, MUTED, align='center', a=ramp(t, 5.8, 6.3))  # on "documentation is on GitHub"


SCENES = {'hook': sc_hook, 'title': sc_title, 'problem': sc_problem, 'arch': sc_arch, 'inverter': sc_inverter,
          'bms': sc_bms, 'v1': sc_v1, 'weld': sc_weld, 'v2': sc_v2, 'software': sc_software,
          'charging': sc_charging, 'solar': sc_solar, 'results': sc_results, 'skills': sc_skills, 'outro': sc_outro}


def caption(c, caps, t):
    for s, e, txt in caps:
        if s - .05 <= t <= e + .25:
            a = min(1, (t - s + .05) / .12, (e + .25 - t) / .12)
            c.select_font_face(FONT, cairo.FONT_SLANT_NORMAL, cairo.FONT_WEIGHT_BOLD)
            c.set_font_size(38)
            w = c.text_extents(txt)[4]
            rrect(c, W / 2 - w / 2 - 28, H - 118, w + 56, 66, 14); rgba(c, (0, 0, 0), .62 * a); c.fill()
            text(c, txt, W / 2, H - 72, 38, (1, 1, 1), True, 'center', a=a)
            break


def envelope(path, n):
    a, sr = sf.read(path)
    hop = sr / FPS
    out = np.zeros(n)
    for i in range(n):
        seg = a[int(i * hop):int((i + 1) * hop)]
        out[i] = np.sqrt(np.mean(seg ** 2)) if len(seg) else 0
    out = np.clip(out / (np.percentile(out[out > 0], 90) + 1e-9), 0, 1)
    return np.convolve(out, np.ones(3) / 3, 'same')


def render_scene(meta, only_frames=None):
    name, D, caps = meta['name'], meta['dur'], meta['caps']
    n = int(round(D * FPS))
    env = envelope(f'{ROOT}/audio/c_{name}.wav', n)
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    fn = SCENES[name]
    if only_frames is None:
        tmp = f'{ROOT}/scenes/{name}.tmp.mp4'
        p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgra', '-s', f'{W}x{H}',
                              '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20',
                              '-pix_fmt', 'yuv420p', tmp], stdin=subprocess.PIPE)
    frames = only_frames if only_frames is not None else range(n)
    for i in frames:
        t = i / FPS
        c.set_source_surface(BGS, 0, 0); c.paint()
        c.save(); fn(c, t, D, float(env[min(i, n - 1)])); c.restore()
        caption(c, caps, t)
        f = min(1, t / .3, (D - t) / .3)
        if f < 1:
            c.rectangle(0, 0, W, H); rgba(c, (0.02, .03, .06), 1 - max(f, 0)); c.fill()
        surf.flush()
        if only_frames is None:
            p.stdin.write(bytes(surf.get_data()))
        else:
            surf.write_to_png(f'{ROOT}/stills/{name}_{i:05d}.png')
    if only_frames is None:
        p.stdin.close(); rc = p.wait()
        if rc == 0: os.replace(tmp, f'{ROOT}/scenes/{name}.mp4')
        return rc


def render_poster():
    """title card with everything visible and Volt waving; the centre stays free for the play button"""
    surf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H)
    c = cairo.Context(surf)
    c.set_source_surface(BGS, 0, 0); c.paint()
    sc_title(c, 10.6, 11.0, 0.0, arm=1.0, up=185, down=110)
    surf.write_to_png(f'{ROOT}/stills/poster.png')


if __name__ == '__main__':
    os.makedirs(f'{ROOT}/scenes', exist_ok=True); os.makedirs(f'{ROOT}/stills', exist_ok=True)
    mode = sys.argv[1]
    if mode == 'poster':
        render_poster(); sys.exit()
    T = json.load(open(f'{ROOT}/timing.json'))
    names = sys.argv[2:] or [m['name'] for m in T]
    for m in T:
        if m['name'] not in names: continue
        if mode == 'stills':
            n = int(m['dur'] * FPS)
            render_scene(m, [int(n * .6), n - 20])
        else:
            print(m['name'], render_scene(m), flush=True)
