"""Upbeat background track (synthesized, royalty-free): 112 bpm, C-G-Am-F."""
import numpy as np, soundfile as sf, sys
SR = 48000
DUR = float(sys.argv[1]) if len(sys.argv) > 1 else 202.0
N = int(DUR * SR); t = np.arange(N) / SR
BPM = 112; beat = 60 / BPM; bar = 4 * beat
rng = np.random.default_rng(3)
out = np.zeros(N)

def note(f): return 440 * 2 ** ((f - 69) / 12)
def add(sig, start, gain=1.0):
    s = int(start * SR); e = min(N, s + len(sig))
    if s < N: out[s:e] += sig[:e - s] * gain

# chord progression (MIDI): C, G, Am, F
prog = [[48, 52, 55, 60, 64], [43, 47, 50, 55, 62], [45, 48, 52, 57, 64], [41, 45, 48, 53, 60]]
bass_root = [36, 31, 33, 29]

def kick():
    n = int(.35 * SR); tt = np.arange(n) / SR
    f = 50 + 90 * np.exp(-tt * 35)
    return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 9)
def clap():
    n = int(.22 * SR); tt = np.arange(n) / SR
    nz = rng.standard_normal(n); env = np.exp(-tt * 22) * (1 + .6 * np.exp(-((tt - .012) * 400) ** 2))
    # crude band-pass: difference of smoothings
    k1 = np.convolve(nz, np.ones(3) / 3, 'same'); k2 = np.convolve(nz, np.ones(18) / 18, 'same')
    return (k1 - k2) * env
def hat(open_=False):
    n = int((.18 if open_ else .05) * SR); tt = np.arange(n) / SR
    nz = rng.standard_normal(n); hp = nz - np.convolve(nz, np.ones(4) / 4, 'same')
    return hp * np.exp(-tt * (14 if open_ else 70))
def pluck(m, length=.28):
    n = int(length * SR); tt = np.arange(n) / SR; f = note(m)
    w = np.sin(2 * np.pi * f * tt) + .35 * np.sin(4 * np.pi * f * tt) + .12 * np.sin(6 * np.pi * f * tt)
    return w * np.exp(-tt * 11) * (1 - np.exp(-tt * 400))
def bassn(m, length):
    n = int(length * SR); tt = np.arange(n) / SR; f = note(m)
    w = np.tanh(1.6 * np.sin(2 * np.pi * f * tt)) + .3 * np.sin(np.pi * f * tt)
    return w * np.exp(-tt * 4) * (1 - np.exp(-tt * 300))
def pad(ms, length):
    n = int(length * SR); tt = np.arange(n) / SR
    w = sum(np.sin(2 * np.pi * note(m) * tt * (1 + d)) for m in ms[1:4] for d in (-.002, .002))
    env = np.minimum(1, tt / .6) * np.minimum(1, (length - tt) / .6)
    return w * env

K, C, H, HO = kick(), clap(), hat(), hat(True)
nbars = int(DUR / bar) + 1
arp_pat = [0, 2, 3, 4, 3, 2, 4, 1]
for b in range(nbars):
    t0 = b * bar; ch = prog[b % 4]
    sect = 0 if b < 2 else (1 if b < 6 else 2)       # intro → build → full groove
    if b >= nbars - 2: sect = 0                        # outro
    add(pad(ch, bar + .3), t0, .05)
    for q in range(4):
        tb = t0 + q * beat
        if sect >= 1: add(K, tb, .55)
        if sect >= 2 and q in (1, 3): add(C, tb, .22)
        for e in range(2):
            if sect >= 1: add(HO if (e == 1 and q == 3) else H, tb + e * beat / 2, .10 if e else .06)
        # bass: 8th pulses
        if sect >= 1:
            for e in range(2): add(bassn(bass_root[b % 4] + (12 if e else 0), beat / 2), tb + e * beat / 2, .22)
    # arpeggio 16ths
    for s16 in range(16):
        m = ch[arp_pat[s16 % 8]] + 12
        add(pluck(m), t0 + s16 * beat / 4, .075 if sect == 2 else .05)

# gentle master: fade in/out, soft clip
fade = np.minimum(1, t / 1.5) * np.minimum(1, np.maximum(0, DUR - t) / 3)
out = np.tanh(out * fade * 1.4) * .8
st = np.stack([out, np.roll(out, int(.011 * SR)) * .97], 1)   # light stereo width
sf.write('music.wav', st.astype(np.float32), SR)
print('music', DUR)
