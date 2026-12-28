"""Foto de perfil 1080x1080: o milionário de cartola com a moeda. python3 perfil.py"""
from moeda import *
sf = cairo.ImageSurface(cairo.FORMAT_RGB24, 1080, 1080); c = cairo.Context(sf)
col(c, (.05, .035, .012)); c.paint(); halo(c, 540, 560, 760, GOLD, .75)
h = 1350; r = fig(c, 430, 1790, h, dict(STAND, a1=70, e1=62, a2=-20), WHITE, glow=0); hat(c, r, h)
hx, hy = r['h1']; halo(c, hx + 20, hy - 120, 300, GOLD, .6); coin(c, hx + 20, hy - 120, 125)
sf.flush(); im = np.ndarray((1080, 1080, 4), np.uint8, sf.get_data())[..., :3].copy()
im = cv2.add(im, cv2.convertScaleAbs(cv2.GaussianBlur(im, (0, 0), 30), alpha=.3)); cv2.imwrite(D + '/perfil/foto_perfil.png', im); print(r['head'], (hx, hy))
