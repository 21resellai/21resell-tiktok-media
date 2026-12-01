"""vo_align.py VID mp3 [offset]  -> writes vo_VID.js with per-line [start,end] (video time) + vo_VID.wav (offset applied)
Segments the voice-over on pauses and aligns segments to the script lines by DP on expected duration."""
import sys, re, json, subprocess, numpy as np, scipy.io.wavfile as wf
vid, src = sys.argv[1], sys.argv[2]; OFF = float(sys.argv[3]) if len(sys.argv) > 3 else .45
js = open(f'{vid}.js').read(); txt = re.search(r'const TXT = \[(.*?)\];', js, re.S).group(1)
lines = re.findall(r'"((?:[^"\\]|\\.)*)"', txt); N = len(lines)
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-ac', '1', '-ar', '48000', f'/tmp/{vid}_raw.wav'], check=True)
sr, x = wf.read(f'/tmp/{vid}_raw.wav'); x = x.astype(np.float32) / 32768
hop = int(sr * .01); n = len(x) // hop; env = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1) + 1e-12)
db = 20 * np.log10(env); ref = np.percentile(db[db > -80], 95); thr = ref - 32
speech = db > thr
def segs(min_gap):
    g = int(min_gap / .01); out = []; i = 0
    while i < n:
        if speech[i]:
            j = i
            while True:
                while j < n and speech[j]: j += 1
                k = j
                while k < n and not speech[k]: k += 1
                if k < n and k - j < g: j = k; continue
                break
            if (j - i) * .01 > .08: out.append([i * .01, j * .01])
            i = j
        else: i += 1
    return out
for mg in [.32, .26, .2, .16, .12, .09]:
    S = segs(mg)
    if len(S) >= N: break
# sentence-level mapping: each line has k sentences (., ?, !, or ... followed by space/end)
import re as _re
ks = [max(1, len(_re.findall(r'(\.\.\.|[.?!:])(?=\s|$)', l))) for l in lines]; NS = sum(ks)
best = None
for mg in [.3, .26, .22, .18, .15, .12, .1, .08, .07, .06]:
    T = segs(mg)
    if len(T) >= NS: best = T; break
if best is not None:
    T = [list(t) for t in best]
    while len(T) > NS:
        gi = min(range(len(T) - 1), key=lambda i: T[i + 1][0] - T[i][1]); T[gi][1] = T[gi + 1][1]; del T[gi + 1]
    res = []; k0 = 0
    for k in ks: res.append([T[k0][0] + OFF, T[k0 + k - 1][1] + OFF]); k0 += k
    for l, (s_, e_) in zip(lines, res): print(f'{s_:6.2f} {e_:6.2f}  {l}')
    open(f'vo_{vid}.js', 'w').write('window.VO = ' + json.dumps([[round(s_, 3), round(e_, 3)] for s_, e_ in res]) + ';\n')
    pad = np.zeros(int(OFF * sr), np.float32); y = np.concatenate([pad, x]); wf.write(f'vo_{vid}.wav', sr, (np.clip(y, -1, 1) * 32767).astype(np.int16))
    print('sentence-mode total', round(len(y) / sr, 2)); sys.exit(0)
M = len(S); print('segments', M, 'lines', N)
if M < N: sys.exit('not enough pauses found – check the MP3')
w = np.array([len(l.split()) + (1.5 if '...' in l else 0) + .8 for l in lines]); tot_sp = sum(e - s for s, e in S)
scale = tot_sp / w.sum()
INF = 1e18; dp = np.full((N + 1, M + 1), INF); bk = np.zeros((N + 1, M + 1), int); dp[0][0] = 0
for i in range(1, N + 1):
    for j in range(i, M - (N - i) + 1):
        for k in range(i - 1, j):
            if dp[i - 1][k] >= INF: continue
            d = S[j - 1][1] - S[k][0]; c = np.log(max(d, .05) / (w[i - 1] * scale)) ** 2
            if dp[i - 1][k] + c < dp[i][j]: dp[i][j] = dp[i - 1][k] + c; bk[i][j] = k
res = []; j = M
for i in range(N, 0, -1):
    k = bk[i][j]; res.append([S[k][0] + OFF, S[j - 1][1] + OFF]); j = k
res = res[::-1]
for l, (s, e) in zip(lines, res): print(f'{s:6.2f} {e:6.2f}  {l}')
open(f'vo_{vid}.js', 'w').write('window.VO = ' + json.dumps([[round(s, 3), round(e, 3)] for s, e in res]) + ';\n')
pad = np.zeros(int(OFF * sr), np.float32); y = np.concatenate([pad, x]); wf.write(f'vo_{vid}.wav', sr, (np.clip(y, -1, 1) * 32767).astype(np.int16))
print('total', round(len(y) / sr, 2))
