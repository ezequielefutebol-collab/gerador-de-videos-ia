"""Ferramentas de desenho: pena caligráfica, arredondamento de tinta e
conversão de polígonos em curvas Bézier limpas (ajuste de Schneider)."""
import math
import numpy as np
from shapely.geometry import Polygon, MultiPolygon, MultiPoint, Point
from shapely.ops import unary_union
from shapely import affinity as af

P = Polygon
def U(*g): return unary_union(list(g))

def catmull(pts, n=26):
    """Curva suave que passa pelos pontos."""
    p = np.array(pts, float)
    p = np.vstack([2*p[0]-p[1], p, 2*p[-1]-p[-2]])
    out = []
    for i in range(1, len(p)-2):
        a, b, c, d = p[i-1:i+3]
        for t in np.linspace(0, 1, n, endpoint=False):
            out.append(.5*((2*b)+(c-a)*t+(2*a-5*b+4*c-d)*t*t+(-a+3*b-3*c+d)*t**3))
    out.append(p[-2])
    return np.array(out)

def pena(pts, w, h=None, ang=0, reta=False):
    """Traço de pena chata. w/h: número ou lista (largura varia no percurso)."""
    c = np.array(pts, float) if reta else catmull(pts)
    if reta:
        c = np.vstack([np.linspace(a, b, 12) for a, b in zip(c[:-1], c[1:])])
    h = w if h is None else h
    t = np.linspace(0, 1, len(c))
    f = lambda v: np.interp(t, np.linspace(0, 1, len(v)), v) if hasattr(v, '__len__') else np.full(len(c), float(v))
    W, H = f(w), f(h)
    ca, sa = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    nib = []
    for k in range(28):                      # superelipse: pena de canto macio
        q = 2*math.pi*k/28
        x = math.copysign(abs(math.cos(q))**.5, math.cos(q))/2
        y = math.copysign(abs(math.sin(q))**.5, math.sin(q))/2
        nib.append((x, y))
    nib = np.array(nib)
    R = np.array([[ca, -sa], [sa, ca]])
    pos = [(nib*[W[i], H[i]])@R.T + c[i] for i in range(len(c))]
    return unary_union([MultiPoint(np.vstack([pos[i], pos[i+1]])).convex_hull for i in range(len(pos)-1)])

def tinta(g, conv=3, conc=3):
    """Arredonda cantos externos (conv) e internos (conc) como tinta no papel."""
    g = g.buffer(-conv, 24).buffer(conv, 24)
    return g.buffer(conc, 24).buffer(-conc, 24)

def canoa(cx, cy, L, W, ang=0, bojo=.5):
    """Amêndoa: a canoa vista de cima. Assimetria leve p/ não parecer compasso."""
    n = 60
    t = np.linspace(0, 1, n)
    y = (t-.5)*L
    z = t**(math.log(.5)/math.log(bojo))
    k = (4*z*(1-z))**.97*W/2          # curvatura constante, como casco vergado
    a = np.concatenate([np.c_[k, y], np.c_[-k*.94, y][::-1]])
    return af.translate(af.rotate(P(a).buffer(0), ang, origin=(0, 0)), cx, cy)

def warp(g, f):
    def ring(r):
        c = np.array(r.coords)
        out = []
        for a, b in zip(c[:-1], c[1:]):
            m = max(1, int(np.hypot(*(b-a))/2))
            out += [f(*(a+(b-a)*k/m)) for k in range(m)]
        return out
    gs = g.geoms if hasattr(g, 'geoms') else [g]
    return unary_union([P(ring(q.exterior), [ring(i) for i in q.interiors]).buffer(0) for q in gs])

# ---------- polígono -> Bézier ----------
def _bez(b, t):
    t = np.asarray(t)[:, None]
    return (1-t)**3*b[0]+3*(1-t)**2*t*b[1]+3*(1-t)*t*t*b[2]+t**3*b[3]

def _fit(p, t1, t2, err):
    if len(p) < 3:
        d = np.hypot(*(p[-1]-p[0]))/3
        return [np.array([p[0], p[0]+t1*d, p[-1]+t2*d, p[-1]])]
    d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]
    u = d/d[-1]
    best = None
    for _ in range(6):
        b0, b1, b2, b3 = (1-u)**3, 3*u*(1-u)**2, 3*u*u*(1-u), u**3
        A1, A2 = t1*b1[:, None], t2*b2[:, None]
        C = np.array([[np.sum(A1*A1), np.sum(A1*A2)], [np.sum(A1*A2), np.sum(A2*A2)]])
        r = p-(p[0]*(b0+b1)[:, None]+p[-1]*(b2+b3)[:, None])
        X = np.array([np.sum(A1*r), np.sum(A2*r)])
        det = np.linalg.det(C)
        a = np.linalg.solve(C, X) if abs(det) > 1e-9 else np.array([0, 0])
        if a.min() < d[-1]*.02: a = np.array([d[-1]/3]*2)
        b = np.array([p[0], p[0]+t1*a[0], p[-1]+t2*a[1], p[-1]])
        q = _bez(b, u)
        e = np.sum((q-p)**2, 1)
        k = int(np.argmax(e))
        if best is None or e[k] < best[0]: best = (e[k], k, b)
        if e[k] < err**2: return [b]
        tt = u[:, None]
        d1 = 3*((1-tt)**2*(b[1]-b[0])+2*(1-tt)*tt*(b[2]-b[1])+tt**2*(b[3]-b[2]))
        d2 = 6*((1-tt)*(b[2]-2*b[1]+b[0])+tt*(b[3]-2*b[2]+b[1]))
        num = np.sum((q-p)*d1, 1); den = np.sum(d1*d1, 1)+np.sum((q-p)*d2, 1)
        u = np.clip(u-np.where(np.abs(den) > 1e-9, num/np.where(den == 0, 1, den), 0), 0, 1)
        u = np.maximum.accumulate(u)
    k = min(max(best[1], 1), len(p)-2)
    v = min(4, k, len(p)-1-k); tc = p[k-v]-p[k+v]; tc = tc/(np.hypot(*tc) or 1)
    return _fit(p[:k+1], t1, tc, err)+_fit(p[k:], -tc, t2, err)

def _ring(r, err, canto):
    c = np.array(r.simplify(.03).coords)[:-1]
    # reamostra p/ detectar cantos com vizinhança estável
    seg = np.hypot(*(np.roll(c, -1, 0)-c).T)
    n = len(c)
    ang = np.empty(n)
    for i in range(n):
        a, b = c[i]-c[i-1], c[(i+1) % n]-c[i]
        ang[i] = abs(math.degrees(math.atan2(a[0]*b[1]-a[1]*b[0], a@b)))
    K = [i for i in range(n) if ang[i] > canto]
    if not K: K = [int(np.argmax(c[:, 0]))]
    s = ''
    f = lambda v: ('%.2f' % v).rstrip('0').rstrip('.')
    s = f'M{f(c[K[0]][0])} {f(c[K[0]][1])}'
    for j, k in enumerate(K):
        e = K[(j+1) % len(K)]
        idx = [k]
        i = k
        while True:
            i = (i+1) % n; idx.append(i)
            if i == e: break
        p = c[idx]
        if len(p) == 2:
            s += f'L{f(p[1][0])} {f(p[1][1])}'; continue
        L = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]   # passo uniforme: tangentes estáveis
        z = np.linspace(0, L[-1], max(4, int(L[-1]/.8)+1))
        p = np.c_[np.interp(z, L, p[:, 0]), np.interp(z, L, p[:, 1])]
        un = lambda v: v/(np.hypot(*v) or 1)
        if ang[k] <= canto and len(K) == 1:
            t = un(p[1]-p[-2]); t1, t2 = t, -t
        else:
            t1, t2 = un(p[1]-p[0]), un(p[-2]-p[-1])
        for b in _fit(p, t1, t2, err):
            s += 'C'+' '.join(f(v) for v in b[1:].ravel())
    return s+'Z'

def d(g, err=.22, canto=24):
    gs = g.geoms if hasattr(g, 'geoms') else [g]
    return ''.join(_ring(r, err, canto) for q in gs if q.geom_type == 'Polygon' and q.area > .5
                   for r in [q.exterior, *q.interiors])
