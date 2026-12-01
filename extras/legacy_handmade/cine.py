"""cine.py VID -> mus_VID.wav
Original cinematic trap/motivational score built on the video's own timeline:
window.L (line start/end) + window.SECTIONS (intro|riser|build|drop|drop2|break|hit per line) + window.DUR.
Patterns restart at every section start so drops, impacts and quiet moments land exactly on the cuts."""
import sys, os, json, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, '/home/claude/pl'); os.chdir('/home/claude/pl')
import render
from playwright.sync_api import sync_playwright
V = sys.argv[1]
with sync_playwright() as p:
    b, pg, errs = render.open_page(p, V)
    L = pg.evaluate('L.map(l=>[l.s,l.e])'); DUR = pg.evaluate('window.DUR'); SEC = pg.evaluate('window.SECTIONS'); b.close()
assert len(SEC) == len(L), (len(SEC), len(L))
sr = 48000; N = int((DUR + 1) * sr); t = np.arange(N) / sr; rng = np.random.default_rng(21)
BPM = 140; BEAT = 60 / BPM; BAR = 4 * BEAT
# ---- segments: merge consecutive identical labels
segs = []
for i, lab in enumerate(SEC):
    s = 0 if i == 0 else L[i][0] - .12
    if segs and segs[-1][2] == lab and lab != 'hit': continue
    segs.append([s, None, lab])
for k in range(len(segs)): segs[k][1] = segs[k + 1][0] if k + 1 < len(segs) else DUR + .5
print([(round(a, 2), round(b_, 2), c) for a, b_, c in segs])

def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def add(buf, x, t0, g=1.):
    i0 = int(t0 * sr)
    if i0 >= N or i0 + len(x) <= 0: return
    if i0 < 0: x = x[-i0:]; i0 = 0
    n = min(len(x), N - i0); buf[i0:i0 + n] += x[:n] * g
def env_exp(n, d): return np.exp(-np.arange(n) / sr / d)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=sr, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=sr, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=sr, output='sos'), x)
# ---- instruments
def kick808(f=45, dur=.9, punch=1.):
    n = int(dur * sr); tt = np.arange(n) / sr; fr = f + (150 - f) * np.exp(-tt * 28)
    ph = 2 * np.pi * np.cumsum(fr) / sr; x = np.sin(ph) * np.exp(-tt / (dur * .45)); x = np.tanh(x * 1.8 * punch) * .9
    click = rng.standard_normal(int(.004 * sr)) * .3; x[:len(click)] += click; return x
def clap():
    n = int(.35 * sr); x = np.zeros(n)
    for k, d in enumerate([0, .011, .022]): i = int(d * sr); m = int(.015 * sr); x[i:i + m] += rng.standard_normal(m) * (1 - k * .15)
    tail = rng.standard_normal(n) * env_exp(n, .09) * .5; x += tail; return bp(x, 900, 4200) * 1.4
def hat(open_=False):
    n = int((.22 if open_ else .05) * sr); x = rng.standard_normal(n) * env_exp(n, .07 if open_ else .015); return hp(x, 7500) * .5
def pluck(f, dur=1.6, bright=1.):
    n = int(dur * sr); tt = np.arange(n) / sr
    x = sum(a * np.sin(2 * np.pi * f * h * tt + rng.random() * 6) * np.exp(-tt * (2.4 + h * 1.2 / bright)) for h, a in [(1, 1), (2, .5), (3, .25), (4, .12), (6, .05)])
    return x * (1 - np.exp(-tt * 400))
def bell(f, dur=3.):
    n = int(dur * sr); tt = np.arange(n) / sr
    return (np.sin(2 * np.pi * f * tt) + .4 * np.sin(2 * np.pi * f * 2.76 * tt) * np.exp(-tt * 2) + .2 * np.sin(2 * np.pi * f * 5.4 * tt) * np.exp(-tt * 4)) * np.exp(-tt * 1.1) * (1 - np.exp(-tt * 300))
def padchord(ms, dur, cutoff=1200):
    n = int(dur * sr); tt = np.arange(n) / sr; x = np.zeros(n)
    for m in ms:
        f = mtof(m)
        for d in (-.004, 0, .004): x += sum(np.sin(2 * np.pi * f * (1 + d) * k * tt) / k for k in range(1, 7))
    e = np.minimum(1, tt / .6) * np.minimum(1, (dur - tt) / .5).clip(0); return lp(x * e, cutoff) * .018
def sub(f, dur):
    n = int(dur * sr); tt = np.arange(n) / sr; e = np.minimum(1, tt / .01) * np.minimum(1, (dur - tt) / .08).clip(0) * np.exp(-tt * .6)
    return np.tanh(np.sin(2 * np.pi * f * tt) * 1.6) * e * .55
def noise_sweep(dur, f0, f1, up=True):
    n = int(dur * sr); x = rng.standard_normal(n); out = np.zeros(n); B = 2048
    for i in range(0, n, B):
        u = i / n; fc = f0 * (f1 / f0) ** u; lo, hi = max(40, fc * .7), min(sr / 2 - 100, fc * 1.4)
        out[i:i + B] = bp(x[i:i + B], lo, hi, 1)
    a = np.linspace(0, 1, n) ** 2 if up else np.linspace(1, 0, n) ** 2; return out * a
def impact():
    n = int(3.5 * sr); tt = np.arange(n) / sr; fr = 32 + 90 * np.exp(-tt * 9)
    x = np.sin(2 * np.pi * np.cumsum(fr) / sr) * np.exp(-tt / 1.1) * 1.1 + lp(rng.standard_normal(n), 900) * np.exp(-tt / .35) * .9
    return np.tanh(x * 1.4)
def whoosh(dur=.45):
    x = noise_sweep(dur, 400, 5000); n = len(x); return x * np.sin(np.linspace(0, np.pi, n)) * .6
# ---- harmony: Am F Dm E (i VI iv V)
PROG = [(57, [57, 60, 64]), (53, [53, 57, 60]), (50, [50, 53, 57]), (52, [52, 56, 59])]
music = np.zeros(N); padb = np.zeros(N); drums = np.zeros(N); fx = np.zeros(N); send = np.zeros(N)
for si, (s, e, lab) in enumerate(segs):
    dur = e - s; nb = int(np.ceil(dur / BAR)) + 1
    prev = segs[si - 1][2] if si else None
    # pad everywhere (level by section)
    pv = {'intro': 1., 'riser': 1.1, 'build': .9, 'drop': .75, 'drop2': .8, 'break': 1.2, 'hit': 1.2}[lab]
    cut = {'intro': 900, 'riser': 1500, 'build': 1300, 'drop': 2200, 'drop2': 2600, 'break': 700, 'hit': 1100}[lab]
    for bi in range(nb):
        t0 = s + bi * BAR
        if t0 >= e: break
        root, ch = PROG[bi % 4]; d = min(BAR * 1.05, e - t0 + .4)
        add(padb, padchord(ch, d, cut), t0, pv)
        if lab in ('intro', 'break', 'hit', 'riser'):
            arp = [ch[0] + 12, ch[2] + 12, ch[1] + 24, ch[2] + 12] if lab != 'riser' else [ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[0] + 24] * 2
            step = BEAT if lab != 'riser' else BEAT / 2
            for k, m in enumerate(arp):
                tk = t0 + k * step
                if tk < e - .05: x = bell(mtof(m), 2.4) * (.13 if k % 2 == 0 else .09); add(music, x, tk); add(send, x, tk, .9)
        if lab in ('build', 'drop', 'drop2'):
            add(music, sub(mtof(root - 12), min(BAR, e - t0)), t0, .0 if lab == 'build' else .35)
            # plucked melody (sparse in build, busier in drops)
            mel = [ch[2] + 12, ch[1] + 12, ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[0] + 24, ch[2] + 12, ch[1] + 12]
            for k, m in enumerate(mel if lab != 'build' else mel[::2]):
                tk = t0 + k * (BEAT / 2 if lab != 'build' else BEAT)
                if tk < e - .05: x = pluck(mtof(m), 1.2, 1.3 if lab == 'drop2' else 1.) * (.11 if lab == 'build' else .14); add(music, x, tk); add(send, x, tk, .5)
        # drums
        if lab == 'build':
            for q in range(4):
                tk = t0 + q * BEAT
                if tk < e: add(drums, kick808(50, .35, .7), tk, .55) if q in (0, 2) else None; add(drums, hat(), tk + BEAT / 2, .25) if tk + BEAT / 2 < e else None
        if lab in ('drop', 'drop2'):
            ks = [0, 1.5, 2.75] if bi % 2 == 0 else [0, .75, 2.5]
            for q in ks:
                tk = t0 + q * BEAT
                if tk < e - .02: add(drums, kick808(mtof(root - 24) * 1.0, .8), tk, .8)
            for q in (2,):
                tk = t0 + q * BEAT
                if tk < e: add(drums, clap(), tk, .55); add(send, clap(), tk, .25)
            nh = 16 if (lab == 'drop2' or bi % 2) else 8
            for q in range(nh):
                tk = t0 + q * BAR / nh
                if tk < e: add(drums, hat(open_=(q == nh - 2 and bi % 2 == 1)), tk, .3 if q % 2 == 0 else .2)
            if bi % 4 == 3:  # trap hat roll at bar end
                for q in range(6):
                    tk = t0 + 3 * BEAT + q * BEAT / 6
                    if tk < e: add(drums, hat(), tk, .18 + q * .02)
    # transitions / fx
    if lab == 'riser' or (lab in ('drop', 'drop2') and prev in ('intro', 'build', 'break')):
        pass
    if lab == 'riser':
        add(fx, noise_sweep(dur, 250, 9000) * .5, s)
        tt = np.arange(int(dur * sr)) / sr; add(fx, np.sin(2 * np.pi * np.cumsum(110 * 2 ** (tt / dur * 2)) / sr) * (tt / dur) ** 2 * .12, s)
    nxt = segs[si + 1][2] if si + 1 < len(segs) else None
    if nxt in ('drop', 'drop2', 'hit') and lab not in ('drop', 'drop2') and lab != 'riser':
        add(fx, noise_sweep(min(1.6, dur), 300, 7000) * .35, e - min(1.6, dur))
    if lab in ('drop', 'drop2', 'hit') and prev != lab:
        add(fx, impact(), s, .9); add(send, impact(), s, .3)
    if lab == 'break' and prev in ('drop', 'drop2', 'build'):
        add(fx, noise_sweep(1.2, 6000, 300, up=False) * .3, s)
# whoosh on every line change (subtle)
for i in range(1, len(L)): add(fx, whoosh(.42), L[i][0] - .3, .22)
# final chord tail at the end screen
fin = L[-1][1] + .2; add(padb, padchord([45, 57, 60, 64, 69], DUR - fin + .5, 1600), fin, 1.3)
for k, m in enumerate([69, 72, 76, 81]): x = bell(mtof(m), 3.5) * .12; add(music, x, fin + k * .18); add(send, x, fin + k * .18)
# ---- "silence before the drop": duck everything except fx in the last half beat before drop/hit starts
gate = np.ones(N)
for si, (s, e, lab) in enumerate(segs):
    if si and lab in ('drop', 'drop2', 'hit') and segs[si - 1][2] != lab:
        a, b_ = int((s - BEAT * .5) * sr), int(s * sr); gate[max(0, a):b_] = np.linspace(1, .05, max(1, b_ - max(0, a)))
music *= gate; padb *= gate; drums *= gate
# ---- reverb
ir_t = np.arange(int(2.8 * sr)) / sr; ir = rng.standard_normal(len(ir_t)) * np.exp(-ir_t * 2.2); ir = lp(ir, 5000); ir /= np.sqrt((ir ** 2).sum())
wet = fftconvolve(send + padb * .6, ir)[:N] * .5
mix = music + padb + drums * .9 + fx + wet
mix = hp(mix, 30); mix *= np.minimum(1, t / .8)
mix[int((DUR - .35) * sr):] *= np.linspace(1, 0, N - int((DUR - .35) * sr))
mix /= np.max(np.abs(mix)) + 1e-9; mix *= .9
st = np.stack([mix, np.roll(mix, int(.012 * sr)) * .96 + mix * .04], 1)
wf.write(f'mus_{V}.wav', sr, (st * 32767).astype(np.int16)); print('ok', V, round(DUR, 2))
