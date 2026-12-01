import base64, os, subprocess, sys, time
from playwright.sync_api import sync_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
FPS = int(os.environ.get("FPS", "30"))
END = 27.0
CHUNKS = [0, 4.5, 9, 13.5, 18, 22.5, END]


def open_page(p, v):
    b = p.chromium.launch(executable_path='/usr/bin/google-chrome',
                          args=['--allow-file-access-from-files', '--disable-web-security'])
    pg = b.new_page(viewport={'width': 1920, 'height': 1080})
    errs = []
    pg.on('pageerror', lambda e: errs.append(str(e)))
    pg.on('console', lambda m: errs.append('console: ' + m.text) if m.type == 'error' else None)
    pg.goto('file://' + os.path.join(HERE, f'{v}.html'))
    pg.evaluate('window.ready')
    if errs: print('\n'.join(errs), flush=True)
    return b, pg, errs


MB = int(os.environ.get("MB", "0"))
def grab(pg, t, q=0.93):
    if MB:
        d = pg.evaluate(f"(() => drawMB({t:.5f}, {FPS}, {MB}, 0.5).toDataURL('image/jpeg', {q}))()")
    else:
        d = pg.evaluate(f"(() => {{ draw({t:.5f}); return cv.toDataURL('image/jpeg', {q}); }})()")
    return base64.b64decode(d.split(',', 1)[1])


def stills(v, times):
    from PIL import Image
    import io
    out = os.path.join(HERE, 'stills'); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b, pg, errs = open_page(p, v)
        ims = []
        t0 = time.time()
        for t in times:
            im = Image.open(io.BytesIO(grab(pg, t)))
            im.save(os.path.join(out, f'{v}_{t:05.2f}.jpg'), quality=90)
            ims.append(im.resize((480, 270)))
        print('avg ms/frame', round((time.time() - t0) / len(times) * 1000), flush=True)
        if errs: print('\n'.join(errs[:10]))
        b.close()
    cols = 4; rows = (len(ims) + cols - 1) // cols
    sh = Image.new('RGB', (480 * cols, 270 * rows))
    for i, im in enumerate(ims): sh.paste(im, ((i % cols) * 480, (i // cols) * 270))
    sh.save(os.path.join(out, f'{v}_sheet.jpg'), quality=85)


def render(v, which=None):
    out = os.path.join(HERE, 'out' + ('' if FPS == 30 else str(FPS)), v); os.makedirs(out, exist_ok=True)
    with sync_playwright() as p:
        b, pg, errs = open_page(p, v)
        CH = {'K1': [0, 4.5, 9, 13.5, 18, 23.6], 'K2': [0, 4.5, 9, 13.5, 18, 22.5, 26.5], 'K3': [0, 5, 10, 15, 21.05]}.get(v) or ([0, 4, 8, 12, 16] if v == 'H' else ([0, 4.5, 9, 13.5, 18, 22.5, 26.5] if v == 'T1' else ([0, 4.5, 9, 13.5, 18, 23.6] if v == 'T2' else ([0, 5, 10, 15, 21.05] if v == 'T3' else CHUNKS))))
        if v.startswith(('M', 'PL', 'G', 'N', 'R', 'E', 'W')):
            DUR = pg.evaluate('window.DUR'); CH = [x * 5.0 for x in range(int(DUR // 5) + 1)]
            if DUR - CH[-1] < 1.5: CH[-1] = DUR
            else: CH.append(DUR)
        for i in range(len(CH) - 1):
            if which and i not in which: continue
            a, z = CH[i], CH[i + 1]
            n0, n1 = round(a * FPS), round(z * FPS)
            tmp = os.path.join(out, f'c{i}.tmp.mp4'); fin = os.path.join(out, f'c{i}.mp4')
            if os.path.exists(fin): continue
            ff = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'image2pipe', '-framerate', str(FPS),
                                   '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-crf', '18', '-preset', 'veryfast',
                                   '-pix_fmt', 'yuv420p', '-r', str(FPS), tmp], stdin=subprocess.PIPE)
            for n in range(n0, n1): ff.stdin.write(grab(pg, n / FPS))
            ff.stdin.close()
            if ff.wait() == 0: os.replace(tmp, fin); print(v, 'chunk', i, 'ok', flush=True)
            else: print(v, 'chunk', i, 'FAILED', flush=True)
        if errs: print('\n'.join(errs[:10]))
        b.close()


if __name__ == '__main__':
    v = sys.argv[2]
    if sys.argv[1] == 'stills': stills(v, [float(x) for x in sys.argv[3:]])
    else: render(v, [int(x) for x in sys.argv[3:]] or None)
