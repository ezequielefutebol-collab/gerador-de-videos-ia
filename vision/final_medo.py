"""Acabamento de MEDO em 4K: brilho, cor, vinheta, grão e textos nativos em 2160x3840.
uso: python3 final_medo.py <quadros> <som.wav> <saida.mp4> [largura]   |   ... folha <t,t,..> <saida.jpg>"""
import sys, json, os, subprocess, glob, math, numpy as np, cv2, cairo
from multiprocessing import Pool
FPS = 30; cl = lambda x: max(0., min(1., x)); seg = lambda t, a, b: cl((t-a)/(b-a)); ease = lambda x: cl(x)**2*(3-2*cl(x))
Q = sys.argv[1]; W = int(sys.argv[4]) if len(sys.argv) > 4 and sys.argv[4].isdigit() else 2160; H = W*16//9; U = W/1080
CUTS = [4.45, 7.2, 9.25, 11.1, 14.2, 16.9, 18.45, 21.1, 24.3, 26.9, 29.6, 33.0]
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = 1-.42*np.clip(((xx-W/2)/(W*.82))**2+((yy-H/2)/(H*.66))**2, 0, 1); VIG = cv2.merge([VIG]*3); del yy, xx
def font(c, s, w): c.select_font_face('Inter '+w, 0, 0); c.set_font_size(s)
def txt(c, s, x, y, size, rgb, a, w='ExtraBold', sp=0., sh=1.):
    font(c, size, w); ws = [c.text_extents(ch).x_advance+sp for ch in s]; X = x-(sum(ws)-sp)/2
    for ps in (1, 0):
        q = X
        for ch, d in zip(s, ws):
            c.move_to(q, y); c.text_path(ch); q += d
        if ps: c.set_source_rgba(0, 0, 0, min(1, .8*sh)*a); c.set_line_width(size*.17); c.set_line_join(1); c.stroke()
        else: c.set_source_rgba(*rgb, a); c.fill()
    return sum(ws)
def overlay(t, d):
    sf = cairo.ImageSurface(cairo.FORMAT_ARGB32, W, H); c = cairo.Context(sf); c.scale(U, U); used = False
    # etiqueta presa ao medo
    show = [(0, 4.45), (7.2, 9.25), (14.2, 16.9), (18.45, 21.1), (24.3, 29.4)]
    for a, b in show:
        if a <= t < b:
            al = (1 if a == 0 else seg(t, a, a+.12))*(1-seg(t, 29., 29.4)); x, y = d['fear'][0]*1080, (1-d['fear'][1])*1920
            x = min(max(x, 190), 890); y = min(max(y-26, 292), 1500); h = d['h']; used = True; near = 26.9 <= t
            rel = seg(t, 26.9, 27.2); s = 1+.16*max(0, 1-abs(t-round(t*FPS)/FPS))*0
            txt(c, 'MEDO', x, y-74, 50, (1, .2, .22), al, 'Black', 5); txt(c, f'{h:.1f} m'.replace('.', ','), x, y-14, 62, (1, 1, 1), al, 'ExtraBold')
    # frases curtas
    for a, b, l in ((12.0, 14.1, [('Não tem mais', (1, 1, 1)), ('pra onde recuar.', (1, 1, 1))]),):
        if a <= t < b:
            used = True; al = ease(seg(t, a, a+.35))*(1-seg(t, b-.25, b)); g = cairo.LinearGradient(0, 1080, 0, 1920); g.add_color_stop_rgba(0, .02, .01, .03, 0); g.add_color_stop_rgba(.4, .02, .01, .03, .72*al); g.add_color_stop_rgba(1, .02, .01, .03, .85*al); c.set_source(g); c.paint()
            for i, (s, rgb) in enumerate(l): txt(c, s, 540, 1390+i*84, 74, rgb, al*ease(seg(t, a+i*.35, a+.35+i*.35)), 'ExtraBold', -1)
    if t >= 34.4:
        used = True; out = 1-seg(t, 37.75, 38.)
        font(c, 122, 'Black'); w1, w2 = (sum(c.text_extents(q).x_advance+1 for q in z) for z in ('LEVA', 'ELE')); g = 40; x0 = 540-(w1+g+w2)/2
        for s, x, y, sz, a in (('LEVA', x0+w1/2, 430, 122, 34.55), ('ELE', x0+w1+g+w2/2, 430, 122, 34.8), ('JUNTO.', 540, 566, 138, 35.15)):
            k = ease(seg(t, a, a+.3)); txt(c, s, x, y+16*(1-k), sz, (1, 1, 1) if s != 'JUNTO.' else (1, .74, .3), k*out, 'Black', 1)
    if not used: return None
    sf.flush(); return np.ndarray((H, W, 4), np.uint8, sf.get_data()).copy()
def frame(f):
    t = f/FPS; im = cv2.imread(f'{Q}/{f:05d}.png'); d = json.load(open(f'{Q}/{f:05d}.json'))
    im = cv2.bilateralFilter(im, 5, 9, 3) # tira o pontilhado das sombras sem borrar contornos
    b = cv2.resize(im, (270, 480), interpolation=cv2.INTER_AREA).astype(np.float32); hi = np.maximum(b-105, 0)*1.1
    gl = cv2.GaussianBlur(hi, (0, 0), 3)*.22+cv2.GaussianBlur(hi, (0, 0), 14)*.22+cv2.GaussianBlur(hi, (0, 0), 46)*.20
    im = cv2.resize(im, (W, H), interpolation=cv2.INTER_LANCZOS4); im = cv2.addWeighted(im, 1.28, cv2.GaussianBlur(im, (0, 0), 1.5*U), -.28, 0).astype(np.float32)
    gl = cv2.resize(gl, (W, H), interpolation=cv2.INTER_CUBIC); im = im+gl*(1-im/330)
    #, (W, H), interpolation=cv2.INTER_CUBIC); im *= VIG
    l = im.max(2, keepdims=True)/255; g = np.clip((im[..., 2:3]-im[..., :1])/255*2.2, 0, 1)*np.clip(l*1.3-.35, 0, 1)*np.clip(im[..., 1:2]/np.maximum(im[..., 2:3], 1)*2-.9, 0, 1) # dourado mais vivo só nas luzes quentes
    im *= 1-g*np.array([.34, .10, 0], np.float32)
    fl = sum(a*math.exp(-(t-q)*9) for q, a in ((18., .5), (20., .22), (31.35, .45)) if 0 <= t-q < .6); im = im*(1+fl*.5)+fl*np.array([14, 26, 38], np.float32)
    rs = np.random.RandomState(f % 12); gr = cv2.resize(rs.normal(0, 2.1, (H//2, W//2)).astype(np.float32), (W, H), interpolation=cv2.INTER_LINEAR); im += gr[..., None]
    o = overlay(t, d)
    if o is not None:
        a = o[..., 3:].astype(np.float32)/255; im = im*(1-a)+o[..., :3]
    if t > 37.6: im = im*(1-ease(seg(t, 37.6, 37.97)))
    return np.clip(im, 0, 255).astype(np.uint8)
def chunk(a):
    f0, f1, o = a; cv2.setNumThreads(1)
    if os.path.exists(o): return o
    p = subprocess.Popen(f'ffmpeg -y -loglevel error -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r {FPS} -i - -c:v libx264 -threads 1 -crf 19 -preset veryfast -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 {o}.t.mp4'.split(), stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(f).tobytes())
    p.stdin.close(); assert p.wait() == 0; os.rename(o+'.t.mp4', o); return o
if __name__ == '__main__':
    if 'folha' in sys.argv:
        i = sys.argv.index('folha'); W_ = 360; ims = [cv2.resize(frame(round(float(t)*FPS)), (W_, 640), interpolation=cv2.INTER_AREA) for t in sys.argv[i+1].split(',')]
        while len(ims) % 5: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(sys.argv[i+2], np.vstack([np.hstack(ims[j:j+5]) for j in range(0, len(ims), 5)]))
    else:
        tmp = sys.argv[3]+f'_{W}_partes'; os.makedirs(tmp, exist_ok=True); J = [(f, min(1140, f+38), f'{tmp}/{f:05d}.mp4') for f in range(0, 1140, 38)]
        with Pool(4 if W < 2000 else 3) as p: fs = p.map(chunk, J, chunksize=1)
        open(tmp+'/l.txt', 'w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in fs))
        subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'concat', '-safe', '0', '-i', tmp+'/l.txt', '-i', sys.argv[2], '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', sys.argv[3]], check=True)
