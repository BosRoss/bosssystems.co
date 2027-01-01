"""Checks T-shirt print art (transparent PNG) before it is uploaded. Changes nothing.
Use: python3 art_check.py [--top-mark] FILE.png ...      python3 art_check.py --self-test FILE.png
--top-mark: the widest shape in the top line (a logo between words) must sit on the center line.
Needs opencv, numpy and Pillow. It can't judge taste: a person still has to look at the art."""
import sys
import cv2, numpy as np
from PIL import Image

MIN_W, DPI, SPECK, THIN, OFF = 3600, 300, 60, 5, .003  # px, dots per inch, px area, px wide, share of the width
FAINT, DOT = 8, 4  # ignored as too small to see: pixels under 3% strength (left by resizing), dots under 4 px

def top_mark(al):
    ink = al > 40; rows = ink.any(1); y = end = int(rows.argmax()); gap = 0
    for r in range(y, len(rows)):
        if rows[r]: end, gap = r, 0
        else:
            gap += 1
            if gap > len(rows) * .006: break
    x = np.where(ink[y:end + 1].any(0))[0]; cut = np.where(np.diff(x) > 1)[0]
    runs = list(zip(np.r_[x[0], x[cut + 1]], np.r_[x[cut], x[-1]] + 1))
    a, b = max(runs, key=lambda r: r[1] - r[0]); return (a + b) / 2, len(runs)

def check(im, top=False):
    bad = []
    if im.mode != 'RGBA': return ['no transparent background']
    a = np.array(im); al = a[..., 3]; H, W = al.shape
    if W < MIN_W: bad.append(f'only {W} px wide, want {MIN_W}')
    if not im.info.get('dpi') or abs(im.info['dpi'][0] - DPI) > 1: bad.append(f'not marked {DPI} dpi')
    if max(al[0, 0], al[0, -1], al[-1, 0], al[-1, -1]) > 0: bad.append('background is not clear in the corners')
    solid = (al > 200).astype('uint8')
    if not solid.any(): return bad + ['no solid art']
    near = cv2.dilate(solid, np.ones((7, 7), 'uint8')); haze = int(((al >= FAINT) & (near == 0)).sum())
    if haze > 200: bad.append(f'{haze} see-through pixels away from solid art')
    n, _, st, _ = cv2.connectedComponentsWithStats((al > 40).astype('uint8'), connectivity=8)
    sp = [tuple(map(int, s[:2])) for s in st[1:] if DOT <= s[4] < SPECK]
    if sp: bad.append(f'{len(sp)} stray specks, first at {sp[0]}')
    thin = [tuple(map(int, s[:2])) for s in st[1:] if s[4] >= SPECK and min(s[2], s[3]) < THIN]
    if thin: bad.append(f'{len(thin)} lines under {THIN} px, first at {thin[0]}')
    for name, e in (('top', solid[0]), ('bottom', solid[-1]), ('left', solid[:, 0]), ('right', solid[:, -1])):
        if e.sum() > 40: bad.append(f'art is cut off at the {name} edge')
    if top:
        c, k = top_mark(al)
        if k < 3: bad.append('no mark between words found in the top line')
        elif abs(c - W / 2) > W * OFF: bad.append(f'top mark is {abs(c - W / 2):.0f} px {"left" if c < W / 2 else "right"} of center')
    return bad

def self_test(f):
    g = Image.open(f); g.load(); A = np.array(g); d = {'dpi': (300, 300)}; out = []
    def mk(fn, info=d):
        a = A.copy(); a = fn(a); i = Image.fromarray(a); i.info.update(info); return i
    def put(y, x, h, w, v=255):
        def fn(a): a[y:y + h, x:x + w] = (200, 200, 200, v); return a
        return fn
    H, W = A.shape[:2]; free = np.where(~(A[..., 3] > 0).any(1))[0]; y = int(free[len(free) // 2])
    cases = {'background': (mk(lambda a: np.dstack([a[..., :3], np.full((H, W), 255, 'uint8')])), 'background'),
        'no alpha': (g.convert('RGB'), 'transparent'), 'small': (mk(lambda a: a[::3, ::3].copy()), 'wide'),
        'dpi': (mk(lambda a: a, {'dpi': (72, 72)}), 'dpi'), 'speck': (mk(put(y, W // 2, 4, 4)), 'specks'),
        'haze': (mk(put(y, 200, 6, 400, 30)), 'see-through'), 'hairline': (mk(put(y, 200, 2, 400)), 'lines under'),
        'cut off': (mk(put(H // 2, W - 60, 200, 60)), 'cut off'), 'off center': (mk(lambda a: np.roll(a, -40, 1)), 'top mark')}
    ok = not check(mk(lambda a: a), True); print('PASS' if ok else 'FAIL', 'good file passes')
    for k, (i, want) in cases.items():
        hit = any(want in b for b in check(i, True)); ok &= hit; print('PASS' if hit else 'FAIL', 'catches', k)
    return ok

if __name__ == '__main__':
    v = sys.argv[1:]; files = [x for x in v if not x.startswith('--')]
    if not files: sys.exit(__doc__)
    if '--self-test' in v: sys.exit(not self_test(files[0]))
    fail = 0
    for f in files:
        try: b = check(Image.open(f), '--top-mark' in v)
        except Exception as e: b = [f'could not read: {e}']
        fail |= bool(b); print('FAIL' if b else 'PASS', f.split('/')[-1], '; '.join(b))
    sys.exit(fail)
