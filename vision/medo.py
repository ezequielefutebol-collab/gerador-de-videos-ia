"""MEDO — curta 3D da The Vision (Blender/EEVEE). Tudo é função do tempo.
uso (Blender como módulo Python): python medo.py <saida_dir> <percentual> <amostras> <f0> <f1> <passo>   (ou lista: "t:0,1.5,3")"""
import bpy, math, sys, json, os, random
from mathutils import Vector as V, Matrix as M
from bpy_extras.object_utils import world_to_camera_view
FPS, DUR = 30, 38.
cl = lambda x: max(0., min(1., x)); seg = lambda t, a, b: cl((t-a)/(b-a)); lerp = lambda a, b, k: a+(b-a)*k
ease = lambda x: cl(x)**2*(3-2*cl(x)); eout = lambda x: 1-(1-cl(x))**3
def back(x): x = cl(x); return 1+2.2*(x-1)**3+1.2*(x-1)**2
def keys(t, ks, f=ease):
    if t <= ks[0][0]: return ks[0][1]
    for (a, p), (b, q) in zip(ks, ks[1:]):
        if t < b: return lerp(p, q, f(seg(t, a, b))) if not isinstance(p, V) else p.lerp(q, f(seg(t, a, b)))
    return ks[-1][1]
# ---------- roteiro ----------
EDGE = -9.6; FEAR_Y = 5.2; DOOR_Y = 24.
# passos do herói: (inicio, contato, pé, y do pé)
ST = []
def steps(lst, y0):
    y = y0
    for i, (t, d, dy) in enumerate(lst): y += dy; ST.append((t, t+d, i % 2, y))
    return y
_y = steps([(.55, .45, -.75), (1.55, .42, -.8), (2.5, .38, -.85), (3.3, .36, -.9), (4.7, .34, -.95), (5.2, .32, -.95), (5.7, .3, -1.), (6.2, .3, -1.), (6.7, .3, -.9), (7.5, .4, -.55), (8.3, .4, -.42), (9.5, .5, -.36)], 0.)
HEEL = _y
_t, _p = 17.3, HEEL; FW = []
for d, dt, dy in ((.7, 1.55, .95), (.5, .95, 1.), (.42, .72, 1.05), (.36, .5, 1.1), (.32, .42, 1.2), (.3, .38, 1.3), (.28, .36, 1.35), (.28, .36, 1.35), (.28, .38, 1.3), (.32, .44, 1.1), (.36, .52, .9), (.4, .6, .65), (.4, .7, .72)):
    FW.append((_t, d, dy)); _t += dt
n0 = len(ST); y = HEEL
for i, (t, d, dy) in enumerate(FW): y += dy; ST.append((t, t+d, (i+n0) % 2, y))
STOP = y; T_STOP = ST[-1][1]
WALK = 33.0   # caminhada final, de mãos dadas
y = STOP
for i in range(9): y += .62; ST.append((WALK+i*.55, WALK+i*.55+.46, (i+len(FW)+n0) % 2, y))
H_KEYS = [(0, 1.8), (.95, 1.8), (1.35, 3.2), (1.95, 3.2), (2.35, 5), (2.85, 5), (3.2, 7), (3.65, 7), (4.0, 9), (5.0, 9), (6.9, 13), (7.9, 13), (8.4, 16), (8.7, 16), (9.3, 18), (10., 18), (10.8, 20),
          (18.0, 20), (18.35, 16.5), (19.35, 16.5), (19.7, 13), (20.2, 13), (20.5, 10.5), (20.75, 10.5), (21.05, 8.6), (22.6, 5), (24., 2.6), (25.2, 1.5), (26.4, 1.1), (99, 1.1)]
fear_h = lambda t: keys(t, H_KEYS, back if False else ease)
def foot(t, side):
    py = 0.12 if side else -0.12; z = 0; pitch = 0
    for a, b, s, yy in ST:
        if s != side: continue
        if t >= b: py = yy
        elif t >= a:
            k = ease(seg(t, a, b)); z = .16*math.sin(math.pi*k)*(1.4 if 20 < t < 24 else 1); pitch = 25*math.sin(math.pi*k); py = lerp(py, yy, k); break
        else: break
    return py, z, pitch
def hero_y(t):
    return (sum(foot(t+q, s)[0] for s in (0, 1) for q in (-.1, 0, .1)))/6
CONTACTS = [b for a, b, s, y in ST]
if len(sys.argv) > 1 and sys.argv[1] == 'dados':
    print(json.dumps(dict(contatos=CONTACTS, y=[s[3] for s in ST], stop=STOP, tstop=T_STOP, alturas=[(f/FPS, fear_h(f/FPS)) for f in range(int(DUR*FPS))]))); sys.exit()

# ---------- cena ----------
bpy.ops.wm.read_factory_settings(use_empty=True); S = bpy.context.scene
FOG = (.0045, .006, .0125)
def mat(name, base, rough=.6, emit=None, es=0., fog=1., metal=0., bump=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; n = m.node_tree.nodes; l = m.node_tree.links
    b = n['Principled BSDF']; b.inputs['Base Color'].default_value = (*base, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    if emit: b.inputs['Emission Color'].default_value = (*emit, 1); b.inputs['Emission Strength'].default_value = es
    if bump:
        tx = n.new('ShaderNodeTexNoise'); tx.inputs['Scale'].default_value = 5; tx.inputs['Detail'].default_value = 6; co = n.new('ShaderNodeTexCoord'); l.new(co.outputs['Object'], tx.inputs['Vector'])
        bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; l.new(tx.outputs[0], bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
        r = n.new('ShaderNodeMapRange'); r.inputs[3].default_value = rough-.13; r.inputs[4].default_value = rough+.2; l.new(tx.outputs[0], r.inputs[0]); l.new(r.outputs[0], b.inputs['Roughness'])
    if fog:   # névoa por distância, sem ruído
        cam = n.new('ShaderNodeCameraData'); f = n.new('ShaderNodeMapRange'); f.inputs[1].default_value = 9; f.inputs[2].default_value = 75; f.inputs[4].default_value = .93*fog
        e = n.new('ShaderNodeEmission'); e.inputs[0].default_value = (*FOG, 1); mx = n.new('ShaderNodeMixShader')
        l.new(cam.outputs['View Distance'], f.inputs[0]); l.new(f.outputs[0], mx.inputs[0]); l.new(b.outputs[0], mx.inputs[1]); l.new(e.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], n['Material Output'].inputs[0])
    m['b'] = b.name; return m
B = lambda m: m.node_tree.nodes[m['b']].inputs
def mesh(name, vs, fs, m, smooth=True):
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(fs))
    o = bpy.data.objects.new(name, me); S.collection.objects.link(o); return o
def capsule(name, L, r0, r1, m, sx=1., N=28, K=9):
    """cápsula cônica ao longo de +Z, de 0 a L"""
    pr = [(r0*math.sin(a), -r0*math.cos(a)) for a in [math.pi/2*i/K for i in range(K+1)]]
    pr += [(lerp(r0, r1, i/6), L*i/6) for i in range(1, 6)] + [(r1*math.cos(a), L+r1*math.sin(a)) for a in [math.pi/2*i/K for i in range(K+1)]]
    vs = [(max(r, 1e-4)*sx*math.cos(2*math.pi*j/N), max(r, 1e-4)*math.sin(2*math.pi*j/N), z) for r, z in pr for j in range(N)]
    fs = [(i*N+j, i*N+(j+1) % N, (i+1)*N+(j+1) % N, (i+1)*N+j) for i in range(len(pr)-1) for j in range(N)]
    return mesh(name, vs, fs, m)
def box(name, c, s, m):
    x, y, z = [q/2 for q in s]; vs = [(a, b, d) for a in (-x, x) for b in (-y, y) for d in (-z, z)]
    o = mesh(name, vs, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)], m, False); o.location = c; return o

class Fig:
    """Boneco The Vision: cápsulas lisas, olhos acesos e uma luz no peito. Unidades para altura 1."""
    def __init__(s, n, body, eye, heart):
        s.n = n; s.o = {}; s.headk = 1.
        s.LT, s.LS, s.LA, s.LF = .245, .235, .165, .155
        P = dict(torso=(.25, .078, .098, 1.12), thL=(.245, .06, .05, 1), thR=(.245, .06, .05, 1), shL=(.235, .05, .038, 1), shR=(.235, .05, .038, 1), ftL=(.095, .037, .031, 1), ftR=(.095, .037, .031, 1),
                 uaL=(.165, .044, .037, 1), uaR=(.165, .044, .037, 1), faL=(.155, .037, .034, 1), faR=(.155, .037, .034, 1), nk=(.07, .04, .04, 1))
        for k, (L, a, b, sx) in P.items(): s.o[k] = capsule(n+k, L, a, b, body, sx)
        for k in ('haL', 'haR'): s.o[k] = capsule(n+k, .045, .038, .034, body)
        s.o['head'] = capsule(n+'head', .012, .128, .128, body, N=48, K=16)
        for k in ('eyL', 'eyR'): s.o[k] = capsule(n+k, .03, .0165, .0165, eye, N=16, K=6)
        s.o['heart'] = capsule(n+'heart', .001, .024, .024, heart, N=20, K=6)
    def put(s, k, a, b, R=None):
        d = (b-a).normalized(); q = d.to_track_quat('Z', 'Y').to_matrix().to_4x4(); s.o[k].matrix_world = s.W @ M.Translation(a) @ q
    def pose(s, loc, h, yaw, feet, hipz=.5, lean=0., bend=0., armL=(5, 12, 8), armR=(5, 12, 8), head=(0, 0), hk=1., blink=1., handL=None, handR=None, sway=0.):
        """feet: [(frente, z, pitch) esq, dir] em unidades de altura; braços (frente, cotovelo, abertura) em graus; hand*: alvo no mundo"""
        s.W = M.Translation(loc) @ M.Rotation(yaw, 4, 'Z') @ M.Scale(h, 4); r = math.radians; W = s.W; I = W.inverted()
        fwd = (feet[0][0]+feet[1][0])/2 if feet else 0
        hip = V((sway, 0, hipz)); sp = lean
        up = lambda a: V((0, math.sin(r(a)), math.cos(r(a))))
        ch = hip+up(sp)*.25; s.put('torso', hip, ch); nk = ch+up(sp+bend*.5)*.05; J = {}
        for k, sx, ft in (('L', -1, feet[0]), ('R', 1, feet[1])):
            hj = hip+V((sx*.052, 0, -.01)); an = V((sx*.062, ft[0], ft[1]+.04)); d = an-hj; D = min(d.length, s.LT+s.LS-.002); an = hj+d.normalized()*D
            a = math.acos(cl((s.LT**2+D*D-s.LS**2)/(2*s.LT*D))); u = d.normalized(); pf = V((0, u.z, -u.y)); pf = pf if pf.y > 0 else -pf
            kn = hj+u*s.LT*math.cos(a)+pf*s.LT*math.sin(a); s.put('th'+k, hj, kn); s.put('sh'+k, kn, an)
            pt = r(ft[2]); s.put('ft'+k, an+V((0, -.012, -.004)), an+V((0, math.cos(pt), -math.sin(pt)))*.09)
            sh = ch+V((sx*.088, 0, .018)); A = armL if k == 'L' else armR; tgt = handL if k == 'L' else handR
            if tgt is not None:
                g = I @ tgt; d = g-sh; D = min(d.length, s.LA+s.LF-.002); u = d.normalized(); a = math.acos(max(-1, min(1, (s.LA**2+D*D-s.LF**2)/(2*s.LA*D)))); pd = V((sx*.5, -.4, -1)); pd = (pd-u*pd.dot(u)).normalized()
                el = sh+u*s.LA*math.cos(a)+pd*s.LA*math.sin(a); hd = sh+u*D
            else:
                f, e, o = A; dv = lambda f, o: V((sx*math.sin(r(o)), math.sin(r(f))*math.cos(r(o)), -math.cos(r(f))*math.cos(r(o))))
                el = sh+dv(f+sp, o)*s.LA; hd = el+dv(f+sp+e, o*.35)*s.LF
            s.put('ua'+k, sh, el); s.put('fa'+k, el, hd); s.put('ha'+k, hd-(hd-el).normalized()*.01, hd+(hd-el).normalized()*.03); J['h'+k] = W @ hd; J['f'+k] = W @ an
        s.put('nk', ch, nk+V((0, 0, .02)))
        H = M.Translation(nk+up(sp+bend)*(.115*hk)) @ M.Rotation(r(-head[1]), 4, 'Z') @ M.Rotation(r(head[0]), 4, 'X') @ M.Scale(hk, 4)
        s.o['head'].matrix_world = W @ H
        for k, sx in (('eyL', -1), ('eyR', 1)): s.o[k].matrix_world = W @ H @ M.Translation((sx*.045, .1155, -.012-.03*blink*.2)) @ M.Diagonal((1, .5, max(.12, blink), 1))
        s.o['heart'].matrix_world = W @ M.Translation(lerp(0, 1, .74)*(ch-hip)+hip) @ M.Rotation(r(-sp), 4, 'X') @ M.Translation((0, .088, 0)) @ M.Diagonal((1, .45, 1, 1))
        J.update(head=W @ (nk+up(sp+bend)*.115*hk), top=W @ (nk+up(sp+bend)*.27*hk), ch=W @ ch); return J

GOLD, RED = (1, .56, .14), (1, .035, .06)
m_hero = mat('hero', (.82, .84, .9), .42, (.6, .7, 1), .05); m_eye = mat('eye', (1, 1, 1), .4, (.9, .95, 1), 5, 0); m_heart = mat('heart', GOLD, .4, GOLD, 6, 0)
m_fear = mat('fear', (.11, .008, .014), .5, RED, .1, .35); m_feye = mat('feye', RED, .4, RED, 9, 0); m_fheart = mat('fheart', (.05, .01, .01), .4, GOLD, 0, 0)
hero = Fig('H', m_hero, m_eye, m_heart); fear = Fig('F', m_fear, m_feye, m_fheart)
m_fl = mat('floor', (.05, .055, .07), .36, bump=.18); m_side = mat('side', (.028, .03, .04), .8, bump=.5); m_seam = mat('seam', (.008, .008, .01), .8)
PW = 7.; random.seed(4)
y = EDGE-.02
while y < 30:   # lajes com juntas e desníveis mínimos
    box('slab', (0, y+1.5, -.3+random.uniform(-.008, .008)), (PW, 2.975, .6), m_fl); y += 3
box('core', (0, 11+EDGE/2+4, -3.4), (PW-.7, 40, 5.8), m_side)
for i in range(16): # borda quebrada
    x = -PW/2+.25+i*PW/16; d = random.uniform(.15, .7) if abs(x) > .75 else .12; box('brk', (x, EDGE-.02-d/2, -.22-random.uniform(0, .1)), (PW/16*.96, d, .4), m_fl)
lamps = []
for i in range(11):
    yy = EDGE+1.6+i*3
    for sx in (-1, 1):
        mm = mat(f'lamp{i}', GOLD, .4, GOLD, 4, .5) if sx < 0 else lamps[-1][1]
        box('post', (sx*(PW/2-.22), yy, .55), (.2, .2, 1.1), m_side); box('lum', (sx*(PW/2-.22), yy, 1.13), (.22, .22, .1), mm)
        if sx < 0: lamps.append((yy, mm))
m_mono = mat('mono', (.02, .022, .034), .9)
for i in range(34):
    a = random.uniform(-1, 1); yy = random.uniform(-5, 70); x = (random.choice((-1, 1)))*random.uniform(13, 46); hh = random.uniform(8, 44); box('mono', (x, yy, hh/2-24), (random.uniform(3, 7), random.uniform(3, 7), hh), m_mono)
m_door = mat('door', GOLD, .5, (1, .36, .045), 2, 0); DW, DH = 3.0, 6.4
door = box('door', (0, DOOR_Y, DH/2), (DW, .05, DH), m_door)
for sx in (-1, 1): box('jamb', (sx*(DW/2+.28), DOOR_Y, DH/2+.2), (.55, 1., DH+.4), m_side)
box('lint', (0, DOOR_Y, DH+.35), (DW+1.1, 1., .7), m_side)
m_dust = mat('dust', (1, 1, 1), .5, (.7, .75, 1), .7, 0); dust = [(capsule('d', .001, 1, 1, m_dust, N=8, K=3), random.uniform(-5, 5), random.uniform(EDGE-4, 24), random.uniform(.1, 8), random.uniform(.006, .016), random.uniform(0, 6)) for i in range(110)]
rocks = [(box('rk', (0, 0, -99), (random.uniform(.03, .11), random.uniform(.03, .1), random.uniform(.03, .08)), m_fl), random.uniform(-.35, .35), random.uniform(0, .35), random.uniform(.1, .7)) for i in range(16)]
m_ring = mat('ring', GOLD, .5, GOLD, 9, 0)
NR = 72; ring = mesh('ring', [((1 if q else .982)*math.cos(2*math.pi*j/NR), (1 if q else .982)*math.sin(2*math.pi*j/NR), 0) for q in (0, 1) for j in range(NR)], [(j, (j+1) % NR, NR+(j+1) % NR, NR+j) for j in range(NR)], m_ring)
def light(name, typ, rgb, e, **k):
    d = bpy.data.lights.new(name, typ); d.color = rgb; d.energy = e
    for a, b in k.items(): setattr(d, a, b)
    o = bpy.data.objects.new(name, d); S.collection.objects.link(o); return o
def aim(o, p, q, roll=0.): o.matrix_world = M.Translation(p) @ (q-p).to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ M.Rotation(math.radians(roll), 4, 'Z')
L_door = light('Ld', 'AREA', (1, .62, .26), 1500, shape='RECTANGLE', size=DW, size_y=DH); aim(L_door, V((0, DOOR_Y-.25, DH/2)), V((0, 0, 1.2)))
L_key = light('Lk', 'SPOT', (.62, .74, 1), 900, spot_size=math.radians(46), spot_blend=.8, shadow_soft_size=.4)
L_fear = light('Lf', 'POINT', RED, 0, shadow_soft_size=.6); L_rim = light('Lr', 'AREA', (1, .12, .12), 0, size=3.)
L_heart = light('Lh', 'POINT', GOLD, 4, shadow_soft_size=.08)
w = bpy.data.worlds.new('w'); S.world = w; w.use_nodes = True; wn = w.node_tree.nodes; wl = w.node_tree.links; tc = wn.new('ShaderNodeTexCoord'); sx = wn.new('ShaderNodeSeparateXYZ'); cr = wn.new('ShaderNodeValToRGB')
wl.new(tc.outputs['Generated'], sx.inputs[0]); wl.new(sx.outputs[2], cr.inputs[0]); wl.new(cr.outputs[0], wn['Background'].inputs[0]); e = cr.color_ramp.elements
e[0].position = 0; e[0].color = (*FOG, 1); e[1].position = .9; e[1].color = (.0008, .001, .003, 1); k_ = e.new(.12); k_.color = (.010, .0125, .026, 1); k_ = e.new(.42); k_.color = (.0028, .0036, .009, 1)
cd = bpy.data.cameras.new('c'); cam = bpy.data.objects.new('c', cd); S.collection.objects.link(cam); S.camera = cam; cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 36; cd.clip_end = 300; cd.dof.use_dof = True

def shake(t):
    s = 0
    for q, a in [(1.35, .5), (2.35, .7), (3.2, .9), (4., 1.1), (8.4, 1.), (9.3, 1.1), (10.8, .7), (18., 1.7), (19.72, 1.2)]:
        if 0 <= t-q < .9: s += a*math.exp(-(t-q)*6)
    return s
CUTS = [4.45, 7.2, 9.25, 11.1, 14.2, 16.9, 18.45, 21.1, 24.3, 26.9, 29.6, 33.0]
def update(t):
    hy = hero_y(t); fh = fear_h(t); r = math.radians
    fl, fr = foot(t, 0), foot(t, 1); hh = 1.75; back_ = t < 10.2; runk = ease(seg(t, 20.2, 21.2))*(1-ease(seg(t, 23.6, 24.8)))
    span = abs(fl[0]-fr[0])/hh; scared = ease(seg(t, 1, 5))*(1-ease(seg(t, 17.2, 18.4)))
    knl = ease(seg(t, 28.5, 29.4))*(t < WALK)
    hipz = .515-.13*min(1, span**2)*1.4-.02*scared-.02*runk+.006*math.sin(t*2.2)
    feet = [((fl[0]-hy)/hh, fl[1]/hh, fl[2]), ((fr[0]-hy)/hh, fr[1]/hh, fr[2])]
    lean = lerp(2, -9, scared if t < 10.6 else scared*.25)+15*runk+4*seg(t, 17.3, 17.9)*(1-runk)
    look = keys(t, [(0, 0), (1.2, 4), (4, 26), (9.2, 34), (9.7, 34), (10.3, -34), (11.0, -30), (11.6, 14), (14.2, 26), (16.2, 26), (16.7, -8), (17.3, -6), (18.6, 30), (20.4, 14), (24, -6), (26.8, -28), (28.4, -26), (30, 2), (99, 2)])
    sw = (feet[1][0]-feet[0][0]); sa = 62*sw*(1+.25*runk); el = 14+38*runk
    aL = [lerp(-4, 30, scared)-(-sa), el+34*scared, 9+8*scared]; aR = [lerp(-4, 30, scared)-sa, el+34*scared, 9+8*scared]
    dn = ease(seg(t, 10.6, 11.2))*(1-ease(seg(t, 17, 18))); aL[0] -= 26*dn; aR[0] -= 26*dn; aL[1] -= 22*dn; aR[1] -= 22*dn
    guard = ease(seg(t, 14.15, 15.))*(1-ease(seg(t, 16.4, 17.1)))   # encolhe e protege o rosto
    aL = [lerp(aL[0], 98, guard), lerp(aL[1], 66, guard), aL[2]*(1-guard)+4*guard]; aR = [lerp(aR[0], 92, guard), lerp(aR[1], 72, guard), aR[2]*(1-guard)+4*guard]
    wob = math.sin(t*9)*ease(seg(t, 9.9, 10.1))*(1-ease(seg(t, 10.8, 11.6))); lean += 5*wob; aL[2] += 45*abs(wob); aR[2] += 45*abs(wob)
    blink = 1-.93*max(ease(seg(t, 15.4, 15.6))*(1-ease(seg(t, 16.55, 16.7))), *(max(0, 1-abs(t-q)/.08) for q in (2.1, 12.4, 27.6, 31.)))
    if knl: hipz = lerp(hipz, .285, knl); feet = [(lerp(feet[0][0], .16, knl), feet[0][1], feet[0][2]), (lerp(feet[1][0], -.2, knl), feet[1][1]+.012*knl, lerp(feet[1][2], 58, knl))]; lean = lerp(lean, 9, knl)
    # medo
    grow = ease(seg(fh, 1.1, 5)); small = 1-ease(seg(fh, 1.12, 2.4)); fy = FEAR_Y; yaw = math.pi; calm = ease(seg(t, 28.6, 31.6))
    fleet = fy-hy; bend = lerp(0, 38, ease(seg(fh, 5, 18))); hug = small*(1-ease(seg(t, 29.8, 30.6)))
    walking = t >= WALK
    trem = .004*math.sin(t*47)*small*(1-calm); br = .006*math.sin(t*1.7)
    fwid = .03+.03*grow
    fa = lerp(6, 4, ease(seg(fh, 4, 18)))+3*math.sin(t*1.1); reach = ease(seg(t, 13.4, 16.6))*(1-ease(seg(t, 17.9, 18.6)))
    fL = [lerp(fa, 62, hug), lerp(16, 84, hug), lerp(12+4*grow, 4, hug)]; fR = [lerp(fa, 62, hug), lerp(16, 84, hug), lerp(12+4*grow, 4, hug)]
    kw = dict(handR=None, handL=None); hero_hand = None; fear_hand = None; fx = 0; hx = 0
    ffeet = [(.03, 0, 0), (-.03, 0, 0)]; flean = lerp(2, 16, ease(seg(fh, 4, 18)))+10*hug
    if t > 29.4 and not walking:  # mãos se encontram
        mid = V((.02, (hy+fy)/2+.03, .74)); k = ease(seg(t, 29.5, 30.3)); hero_hand = V((.16, hy+.5, .75)).lerp(mid+V((0, -.02, 0)), k); q = ease(seg(t, 30.5, 31.35)); fear_hand = V((-.12, fy-.2, .62)).lerp(mid+V((0, .03, .015)), q) if q > 0 else None
    if walking:
        hx = -.36; fx = .36; yaw = 0; i = max(0, min(8, (t-WALK)/.55)); fy = hy+.02
        cf = []
        for s in (0, 1):
            ph = ((t-WALK)/.4+s) % 2; k = ph if ph < 1 else 2-ph; cf.append(((.17*(2*ease(k)-1)) if ph < 1 else .17*(2*ease(k)-1), .035*math.sin(math.pi*ph) if ph < 1 else 0, 0))
        ffeet = cf; mid = V((0, hy+.05+.05*math.sin((t-WALK)*5.7), .68)); hero_hand = mid; fear_hand = mid+V((.02, 0, 0)); small = 1; calm = 1; look = 2; flean = 3; bend = 0
    if reach > 0: fear_hand = V((3.6, FEAR_Y-3.4, 6.5)).lerp(V((1.5, hy+3.4, 4.6)), reach); 
    fJ = fear.pose(V((fx+trem, fy, 0)), fh, yaw, ffeet, .515+br-.03*hug, flean, bend, fL, fR, (lerp(lerp(-6, -44, ease(seg(fh, 3, 18))), lerp(-26, 14 if not walking else 6, calm), small), 0), 1+.42*small, 1-.45*hug, handR=None if walking else fear_hand, handL=fear_hand if walking else None)
    hJ = hero.pose(V((hx, hy, 0)), hh, 0, feet, hipz, lean, 0, aL, aR, (look, 0), 1.03, blink, handR=hero_hand)
    # cores e luzes
    rel = ease(seg(t, 31.3, 32.2)) if not walking else 1.; f = B(m_fear); f['Base Color'].default_value = (*[lerp(a, b, rel) for a, b in zip((.11, .008, .014), (.82, .84, .9))], 1); f['Emission Color'].default_value = (*[lerp(a, b, rel) for a, b in zip(RED, (.6, .7, 1))], 1); f['Emission Strength'].default_value = lerp(.05+.02*math.sin(t*2)+.03*grow, .05, rel)
    fe = B(m_feye); fe['Emission Color'].default_value = (*[lerp(a, b, rel) for a, b in zip(RED, (.9, .95, 1))], 1); fe['Emission Strength'].default_value = lerp(9, 5, rel)
    B(m_fheart)['Emission Strength'].default_value = 7*ease(seg(t, 30.9, 31.7)) if not walking else 7
    beat = max(math.exp(-((t-11) % .92)*7), .7*math.exp(-(((t-11) % .92-.2) % .92)*7)); hs = keys(t, [(0, 5), (4, 3.5), (9, 1.6), (11, .7), (16.6, .5), (17.95, 1.), (18.1, 12), (19, 7), (99, 7)])*(1+.7*beat*(1 if 9 < t < 17.5 else .1)); B(m_heart)['Emission Strength'].default_value = hs
    L_heart.location = hJ['ch']+V((0, .32, -.02)); L_heart.data.energy = hs*2.2
    for yy, mm in lamps:   # apagam quando ele recua e reacendem em dourado quando passa
        off = ease(seg(hy, yy+.9, yy+.1)) if t < 17.5 else 1-ease(seg(hy+1.2, yy-.6, yy+.2))
        if t < 17.5 and yy > hy: off = max(off, ease(seg(t, 5+(DOOR_Y-yy)*.12, 5.4+(DOOR_Y-yy)*.12)))
        if t > 24: off *= 1-ease(seg(t, 24.2+(yy-FEAR_Y)*.12, 24.8+(yy-FEAR_Y)*.12)) if yy > FEAR_Y-1 else 0
        e = B(mm); e['Emission Color'].default_value = (*[lerp(a, b, off) for a, b in zip(GOLD, RED)], 1); e['Emission Strength'].default_value = lerp(6, .35, off)
    L_door.data.energy = keys(t, [(0, 1500), (20, 1700), (26, 2300), (33, 2600), (38, 7000)]); B(m_door)['Emission Strength'].default_value = keys(t, [(0, 1.7), (26, 1.9), (33, 2.1), (36, 3.2), (38, 14)])
    L_fear.location = V((0, fy-.6*fh**.85-.4, fh*.3)); L_fear.data.energy = (5.5*fh**1.75)*(1-rel); L_fear.data.shadow_soft_size = .1+fh*.03
    aim(L_key, V((-2.6, hy-3.2, 6.2)), V((0, hy+.2, .8))); L_key.data.energy = keys(t, [(0, 700), (9, 420), (16, 260), (18, 900), (99, 800)])
    aim(L_rim, V((3.4, hy+2.4, 3.)), V((0, hy, 1.))); L_rim.data.energy = 130*scared; L_rim.data.color = (1, .12, .12)
    if t > 24.3: aim(L_rim, V((-2.6, (hy+FEAR_Y)/2+2.6, 2.6)), V((0, (hy+FEAR_Y)/2, .7))); L_rim.data.color = (1, .6, .25); L_rim.data.energy = lerp(60, 330, ease(seg(t, 30.8, 31.7))) if t < 33 else 40
    if 9.25 < t < 11.1: aim(L_key, V((3.2, EDGE-2.6, 2.6)), V((0, EDGE+.1, 0))); L_key.data.energy = 520
    for o, x, yy, z, s, p in dust: o.matrix_world = M.Translation((x+.3*math.sin(t*.3+p), yy+.2*math.cos(t*.25+p), (z+t*.09) % 8)) @ M.Scale(s, 4)
    for o, x, d, v in rocks:
        q = t-10.02-d
        o.matrix_world = M.Translation((.06+x, EDGE-.13-v*q, -.02-4.9*q*q)) @ M.Rotation(q*9*v, 4, 'X') if 0 < q < 2.4 else M.Translation((0, 0, -99))
    rk, ry = 0, 0
    for q in (18.0, 19.72): 
        if 0 <= t-q < .9: rk = eout((t-q)/.9)
    if rk: ry = (HEEL+.95+.1) if t < 19.5 else HEEL+1.95
    if 31.35 <= t < 32.4: rk = eout((t-31.35)/1.); ry = (STOP+FEAR_Y)/2
    ring.matrix_world = M.Translation((0, ry, .012)) @ M.Scale(.2+4.2*rk, 4) if 0 < rk < 1 else M.Translation((0, 0, -99)); B(m_ring)['Emission Strength'].default_value = 10*(1-rk)**1.5
    # câmera
    H = V((0, hy, 0)); lens = 35; fst = 4.; foc = None; roll = 0; k = lambda a, b, f=ease: f(seg(t, a, b))
    if t < 4.45: p = V((lerp(.95, 1.25, k(0, 4.4)), hy-lerp(2.7, 3.7, k(.8, 4.4)), lerp(1.25, .5, k(.8, 4.2)))); q = V((.05, 3, keys(t, [(0, 1.25), (1.0, 1.25), (1.6, 1.75), (2.6, 2.5), (3.4, 3.5), (4.3, 4.6)]))); lens = lerp(34, 23, k(.9, 4.2)); fst = 5.6; foc = H+V((0, 1.2, 1))
    elif t < 7.2: q = V((0, hy+.6, .8)); p = V((-(.27*fh+1.1), FEAR_Y-.6, .84*fh+1.6)); lens = lerp(36, 44, k(4.45, 7.2)); fst = 5.; roll = -4; foc = H+V((0, 0, 1))
    elif t < 9.25: p = V((25.5, -3.6, 5.)); q = V((0, -1.9, lerp(6.4, 7.6, k(7.3, 9)))); lens = 26; fst = 16; foc = H
    elif t < 11.1: p = V((1.25, EDGE-1.0, .5-.12*k(9.3, 11))); q = V((.02, EDGE+.12, -.02)); lens = 38; fst = 2.8; foc = V((.1, EDGE+.12, .1)); roll = 3
    elif t < 14.2: p = V((.55, hy+2.0-.55*k(11.1, 14.2), 1.05)); q = V((.0, hy, 1.32)); lens = 52; fst = 2.2; foc = hJ['head']+V((0, .2, 0))
    elif t < 16.9: p = V((.75, hy-2.5, .42)); q = V((.1, hy+4.2, lerp(3.6, 4.3, k(14.2, 16.8)))); lens = lerp(19, 21, k(14.2, 16.9)); fst = 8; foc = H+V((0, .5, 1))
    elif t < 18.45: p = V((1.5, hy+1.75, .24)); q = V((0, HEEL+.5, .27)); lens = 31; fst = 2.8; foc = V((.1, HEEL+.7, .1)); 
    elif t < 21.1: p = V((lerp(1.6, 1.3, k(18.4, 21)), hy-3.6, .75)); q = V((0, 1.5, lerp(5.6, 4.0, k(18.4, 21)))); lens = 22; fst = 8; foc = H+V((0, 0, 1))
    elif t < 24.3: p = V((lerp(2.3, 1.5, k(21.1, 24.3)), hy+lerp(3.3, 2.8, k(21.1, 24.3)), .8)); q = V((-.1, hy+.1, 1.08)); lens = 34; fst = 3.2; foc = H+V((0, .2, 1.2)); roll = -2
    elif t < 26.9: p = V((-1.45, hy-lerp(3.4, 2.5, k(24.3, 26.6)), lerp(1.0, 1.75, k(24.3, 26.6)))); q = V((.05, FEAR_Y, lerp(1.25, .8, k(24.3, 26.6)))); lens = 34; fst = 4.; foc = V((0, FEAR_Y, 1))
    elif t < 29.6: p = V((-1.55, FEAR_Y-1.5+.3*k(26.9, 29.6), 1.3)); q = V((.06, FEAR_Y-.08, .68)); lens = 37; fst = 2.8; foc = fJ['head']
    elif t < 33.: p = V((lerp(4.3, 3.6, k(29.6, 33)), (hy+FEAR_Y)/2-.35, .85)); q = V((0, (hy+FEAR_Y)/2+.02, .78)); lens = 41; fst = 2.8; foc = V((0, (hy+FEAR_Y)/2, .8))
    else: p = V((0, STOP-3.1-.7*k(33, 38), lerp(.85, 1.5, k(33, 38)))); q = V((0, STOP+9, lerp(1.7, 2.35, k(33, 38)))); lens = 33; fst = 5.6; foc = V((0, hy, 1))
    s = shake(t); p = p+V((.012*math.sin(t*1.3), 0, .012*math.sin(t*1.7)))+V((s*.05*math.sin(t*71), 0, s*.05*math.cos(t*63)))*(.4 if t > 16.9 and t < 18.45 else 1)
    aim(cam, p, q, roll+s*.6*math.sin(t*50)); cd.lens = lens*1.0; cd.dof.aperture_fstop = fst; cd.dof.focus_distance = max(.3, ((foc or q)-p).length)
    bpy.context.view_layer.update(); proj = lambda v: tuple(round(x, 4) for x in world_to_camera_view(S, cam, v))
    return dict(t=round(t, 3), h=round(fh, 2), fear=proj(fJ['top']+V((0, 0, .1*fh**.6))), hero=proj(hJ['top']), hand=proj(V((0, (hy+FEAR_Y)/2, .74))))

if __name__ == '__main__':
    out, pct, spp = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(out, exist_ok=True); a = sys.argv[4]
    fr = [round(float(x)*FPS) for x in a[2:].split(',')] if a.startswith('t:') else range(int(a), int(sys.argv[5]), int(sys.argv[6]) if len(sys.argv) > 6 else 1)
    R = S.render; R.engine = 'BLENDER_EEVEE'; R.resolution_x, R.resolution_y, R.resolution_percentage = 1080, 1920, pct; R.image_settings.file_format = 'PNG'; R.image_settings.compression = 20; R.use_persistent_data = True
    S.eevee.taa_render_samples = spp; S.eevee.use_raytracing = '--rt' in sys.argv; S.eevee.use_shadows = True; S.eevee.shadow_resolution_scale = .5; S.eevee.shadow_step_count = 3; L_rim.data.use_shadow = L_heart.data.use_shadow = False; S.view_settings.view_transform = 'AgX'; S.view_settings.look = 'AgX - Medium High Contrast'; S.view_settings.exposure = .35
    for f in fr:
        p = f'{out}/{f:05d}.png'
        if os.path.exists(p) and not a.startswith('t:'): continue
        d = update(f/FPS); R.filepath = p+'.tmp.png'; bpy.ops.render.render(write_still=True); json.dump(d, open(f'{out}/{f:05d}.json', 'w')); os.rename(p+'.tmp.png', p)
