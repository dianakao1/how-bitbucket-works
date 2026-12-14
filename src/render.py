import sys, os, subprocess, time
import numpy as np, cv2
from PIL import Image
from lib import W, H, FPS, BASE
from scenes import SCENES, check

FADE = 0.35
BGIMG = BASE

def frame(i, t):
    fn, dur = SCENES[i]
    a = fn(t)
    k = min(1.0, t / FADE, (dur - t) / FADE)
    if k < 1: a = cv2.addWeighted(a, max(k, 0), BGIMG, 1 - max(k, 0), 0)
    return a

def render_scene(i):
    fn, dur = SCENES[i]
    tmp = f'out/s{i:02d}.tmp.mp4'; final = f'out/s{i:02d}.mp4'
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS),
                          '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '20', '-pix_fmt', 'yuv420p', '-threads', '1', tmp],
                         stdin=subprocess.PIPE)
    n = int(round(dur * FPS))
    for k in range(n):
        p.stdin.write(frame(i, k / FPS).tobytes())
    p.stdin.close()
    if p.wait() == 0: os.replace(tmp, final)
    return i

if __name__ == '__main__':
    os.makedirs('out', exist_ok=True); os.makedirs('stills', exist_ok=True)
    if sys.argv[1] == 'still':
        for spec in sys.argv[2:]:
            i, t = spec.split('@'); i = int(i); t = float(t)
            Image.fromarray(frame(i, t)).save(f'stills/s{i:02d}_{t:05.1f}.png')
    elif sys.argv[1] == 'check':
        check()
    elif sys.argv[1] == 'render':
        ids = [int(x) for x in sys.argv[2:]] or list(range(len(SCENES)))
        from multiprocessing import Pool
        t0 = time.time()
        with Pool(2) as pool:
            for i in pool.imap_unordered(render_scene, ids): print('done', i, round(time.time() - t0, 1), flush=True)
