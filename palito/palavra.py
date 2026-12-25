"""SUA PALAVRA — narrado. O amigo que sempre fura é você."""
import json, os
from engine import *
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(D + '/audio/palavra.json'))
DUR = 50.
CUTS = [3.6, 10.62, 14.3, 18.2, 19.76, 21.04, 22.7, 26.0, 28.7, 32.7, 35.3, 40.76, 44.85]
SHAKES = [(6.9, 16), (9.85, 16), (17.44, 34), (31.28, 38), (34.64, 22), (37.2, 12), (40.0, 14), (43.95, 14), (46.8, 16)]
FLASHES = [(q, .22) for q in CUTS] + [(17.44, .9), (31.28, .9), (43.95, .5), (46.8, .5)]
BL = blocks([
    (3.6, 'Imagina um amigo | que *fura* com você | todo santo dia.'),
    (6.5, 'Segunda, ele | promete: | amanhã eu vou.'), (7.45, 'E *não *vai.'),
    (9.45, 'Terça, promete | de novo.'), (10.62, 'E *não | *aparece.'),
    (14.2, 'Quanto tempo | até você parar | de *acreditar | nele?'),
    (16.1, 'Agora olha | no espelho.'), (17.36, 'Esse amigo...'), (18.2, '*é *você.'),
    (19.76, 'Você prometeu | *treinar.'), (21.04, 'Prometeu | *estudar.'), (22.7, 'Prometeu | *acordar *cedo.'),
    (24.6, 'E furou com a | única pessoa'), (26.0, 'que nunca | vai *embora.'),
    (28.7, 'Por isso você | não *confia | mais em você.'),
    (30.4, 'Não é falta de | motivação.'), (32.6, 'É promessa | *quebrada.'),
    (35.3, 'Então para de | prometer uma | *vida *nova.'), (36.98, 'Promete | +dez +minutos.'), (37.88, 'E +cumpre.'),
    (39.78, 'Amanhã, | dez de novo.'), (40.76, 'E +cumpre.'),
    (43.46, 'Um dia, você vai | prometer algo | +enorme...'), (44.85, 'e vai | +acreditar.'),
    (None, 'Porque a sua | palavra | voltou a | +valer.')], WORDS)
G = 1420

def lamp(c, x, a=1.):
    g = cairo.LinearGradient(0, 760, 0, G); g.add_color_stop_rgba(0, .8, .85, 1, .26*a); g.add_color_stop_rgba(1, .8, .85, 1, .03*a)
    c.set_source(g); c.move_to(x-34, 770); c.line_to(x+34, 770); c.line_to(x+290, G); c.line_to(x-290, G); c.fill()
    line(c, [(x+210, G), (x+210, 740), (x, 740), (x, 765)], GREY, 9, a); rr(c, x-46, 760, 92, 18, 8, WHITE, a=a)

def dissolve(c, x, y, k, rgb, s=1.):
    for i in range(70):
        q = cl(k * 1.5 - rnd(i, 3) * .5)
        if 0 < q < 1: circle(c, x + (rnd(i, 1)-.5)*130*s + 190*q*q*(rnd(i, 6)+.3), y - 430*s*rnd(i, 2) - 190*q*rnd(i, 4), 8*(1-q)*s, rgb, 1-q*.6)

def cal(c, x, y, s, day, t, tx):
    rr(c, x-s/2, y-s/2, s, s*1.05, 20, (.05, .05, .07), WHITE, 5); rr(c, x-s/2, y-s/2, s, s*.3, 16, DIM)
    text(c, day, x, y-s*.27, s*.2)
    cross(c, x, y+s*.17, s*.21, seg(t, tx, tx+.22))

def mirror(c, x, y, w, h, rgb, a=1.):
    rr(c, x-w/2, y-h, w, h, 60, (.05, .055, .08), rgb, 10, a)
    line(c, [(x-w*.3, y-h*.6), (x-w*.02, y-h*.92)], WHITE, 5, .13); line(c, [(x-w*.3, y-h*.45), (x+w*.18, y-h*.94)], WHITE, 5, .09)

def s1(c, t):
    floor(c, G); lamp(c, 380)
    k = eout(seg(t, .25, 1.35)); gone = seg(t, 1.45, 2.5)
    fx = lerp(1130, 770, k)
    if gone < .5: fig(c, fx, G, 430, walk(t) if k < .98 else STAND, GREY, -1, a=1-gone*2, glow=.1)
    dissolve(c, fx, G, gone, GREY)
    p = blend(blend(STAND, dict(STAND, a1=100, e1=20, head=-4), seg(t, .5, .8)), SAD, ease(seg(t, 1.7, 2.6)))
    if .8 < t < 1.7: p = dict(p, e1=20 + 26*math.sin(t*14))
    fig(c, 380, G, 450, p, eyes='sad' if t > 1.9 else 'ok')

def s2(c, t):
    floor(c, G)
    for i, d in enumerate(('SEG', 'TER', 'QUA', 'QUI')):
        z = back(seg(t, 3.65+i*.07, 3.95+i*.07))
        if z > 0: c.save(); c.translate(210+i*220, 800); c.scale(z, z); cal(c, 0, 0, 170, d, t, (6.9, 9.85, 99, 99)[i]); c.restore()
    two = t > 7.5; t0 = 8.2 if two else 5.0
    fr = seg(t, 9.6 if two else 6.6, 10.4 if two else 7.4)
    if fr < .5: fig(c, 880, G, 420, dict(STAND, a1=120+14*math.sin(t*9), e1=30), GREY, -1, a=1-fr*2, glow=.1)
    dissolve(c, 880, G, fr, GREY)
    z = back(seg(t, t0, t0+.25)) * (1-seg(fr, 0, .3))
    if z > .02:
        c.save(); c.translate(555, 1040); c.scale(z, z); c.rotate(-.04)
        rr(c, -200, -52, 400, 104, 40, WHITE); c.move_to(120, 48); c.line_to(170, 40); c.line_to(212, 84); c.fill()
        text(c, 'AMANHÃ EU VOU', 0, 16, 42, BLACK); c.restore()
    fig(c, 210, G, 420, blend(STAND, SAD, seg(t, 6.9, 7.3)*.6 + seg(t, 9.85, 10.2)*.4), eyes='sad' if t > 6.9 else 'ok')

def s3(c, t):
    k = ease(seg(t, 10.9, 13.2)); r = mix(WHITE, RED, k*1.3); floor(c, G)
    x, y, w = 190, 900, 700
    text(c, 'CONFIANÇA', x, y-26, 40, WHITE, .8, 'ExtraBold', 0); text(c, f'{int(100*(1-k))}%', x+w, y-26, 48, r, 1, align=1)
    rr(c, x, y, w, 46, 23, (.08, .08, .1), WHITE, 4)
    if k < .97: rr(c, x+8, y+8, max(30, (w-16)*(1-k)), 30, 15, r)
    for i in range(26):
        q = (t*1.2 + rnd(i)) % 1
        if .02 < k < .97: circle(c, x+(w-16)*(1-k)+10+rnd(i, 2)*20, y+30+q*170, 5*(1-q), r, 1-q)
    fig(c, W/2, G, 400, blend(blend(STAND, SAD, k*2), KNEEL, ease(seg(t, 12.5, 13.3))), mix(WHITE, GREY, k*.7), eyes='sad')

def s4(c, t):
    k = eout(seg(t, 14.4, 15.4)); hit = t >= 17.44
    z = lerp(1, 1.16, ease(seg(t, 15.5, 17.4))) + (.12*eout(seg(t, 17.44, 17.7)) if hit else 0)
    c.save(); c.translate(W/2, 1200); c.scale(z, z); c.translate(-W/2, -1200)
    floor(c, G, rgb=RED if hit else WHITE)
    halo(c, 740, 1120, 520, RED, .5*seg(t, 17.4, 17.55))
    mirror(c, 740, G, 340, 620, RED if hit else GREY)
    c.save(); c.rectangle(575, 800, 330, 620); c.clip()
    fig(c, 740, G-22, 470, blend(STAND, SHAKE, 0), RED if hit else mix(BLACK, GREY, .75*seg(t, 15.3, 16.6)), -1, 'mad' if hit else 'ok', glow=.35 if hit else .05); c.restore()
    fig(c, lerp(40, 330, k), G, 470, blend(walk(t), blend(STAND, dict(STAND, lean=-10, a1=30, a2=-30, e1=30), seg(t, 17.44, 17.6)), seg(t, 15.2, 15.45)))
    c.restore()

def web(c, x, y, r):
    for i in range(5): an = math.radians(i*22.5); line(c, [(x, y), (x+math.cos(an)*r, y+math.sin(an)*r)], WHITE, 2, .5)
    for q in (.35, .6, .85): line(c, [(x+math.cos(math.radians(i*22.5))*r*q, y+math.sin(math.radians(i*22.5))*r*q) for i in range(5)], WHITE, 2, .5)

def stamp(c, t, t0):
    k = seg(t, t0, t0+.14)
    if k > 0:
        c.save(); c.translate(W/2, 890); c.rotate(-.12); z = lerp(2.4, 1, eout(k)); c.scale(z, z)
        rr(c, -270, -66, 540, 132, 16, (.05, .01, .02), RED, 9, .93*k); text(c, 'NÃO CUMPRIU', 0, 25, 70, RED, k); c.restore()

def s5(c, t):
    n = 0 if t < 19.76 else 1 if t < 21.04 else 2; t0 = (18.2, 19.76, 21.04)[n]
    z = lerp(1.1, 1, eout(seg(t, t0, t0+.3))); c.save(); c.translate(W/2, 1200); c.scale(z, z); c.translate(-W/2, -1200)
    floor(c, G)
    if n == 0:
        line(c, [(190, 1330), (890, 1330)], GREY, 14)
        for s in (-1, 1):
            for i, h in enumerate((180, 150, 110)): rr(c, W/2+s*(250+i*46)-18, 1330-h/2, 36, h, 12, (.12, .12, .15), WHITE, 5)
        web(c, 312, 1335, 100)
    elif n == 1:
        line(c, [(200, 1240), (880, 1240)], WHITE, 12)
        for x in (250, 830): line(c, [(x, 1240), (x, G)], WHITE, 10)
        for i, w in enumerate((250, 220, 235)): rr(c, W/2-w/2+i*6, 1190-i*46, w, 42, 8, (.1, .1, .13), WHITE, 5)
        web(c, 420, 1100, 130); line(c, [(760, 1236), (760, 1090), (700, 1040)], GREY, 9)
    else:
        rr(c, 180, 1290, 720, 74, 26, (.1, .1, .13), WHITE, 6); line(c, [(190, 1190), (190, G)], WHITE, 12); line(c, [(890, 1290), (890, G)], WHITE, 12)
        rr(c, 205, 1236, 190, 60, 28, GREY); circle(c, 330, 1210, 52, WHITE)
        line(c, [(330, 1216), (352, 1216)], BLACK, 5)
        rr(c, 390, 1200, 480, 100, 46, (.16, .18, .26), WHITE, 5)
        for i in range(3): q = (t*.7+i/3) % 1; text(c, 'Z', 400+q*90, 1140-q*160, 36+34*q, BLUE, 1-q)
        sx = 6*math.sin(t*60); rr(c, 700+sx, 1010, 180, 100, 24, (.1, .02, .04), RED, 6); text(c, '05:00', 790+sx, 1078, 52, RED)
    c.restore(); stamp(c, t, (19.2, 20.42, 22.16)[n])

def s6(c, t):
    floor(c, G); lamp(c, W/2, .7); k = ease(seg(t, 24.7, 25.7))
    rr(c, 190, 1290, 700, 26, 10, WHITE); [line(c, [(x, 1310), (x, G)], WHITE, 12) for x in (250, 830)]
    fig(c, 330, G, 430, SIT, eyes='sad')
    fig(c, 750, G, 430, blend(SIT, dict(SIT, head=0, lean=6), k), mix(DIM, RED, k), -1, a=.35+.65*k, glow=.25*k)

SH = [(rnd(i, 1)*6.28, .5+rnd(i, 2), rnd(i, 3)*8-4, 30+50*rnd(i, 4)) for i in range(34)]
def s7(c, t):
    floor(c, G)
    if t < 28.7:
        k = ease(seg(t, 27.0, 28.4)); d = lerp(120, 270, k)
        fig(c, W/2-d, G, 450, blend(STAND, SAD, k), WHITE, -1 if k > .5 else 1, 'sad'); fig(c, W/2+d, G, 450, blend(STAND, dict(STAND, a1=40, e1=95, a2=30, e2=100, head=-6), k), RED, 1 if k > .5 else -1, 'mad')
        for i in range(8): line(c, [(W/2+(rnd(i)-.5)*40, 960+i*58), (W/2+(rnd(i+1)-.5)*40, 960+(i+1)*58)], RED, 6, k)
        return
    br = t - 31.28; x, y = W/2, 900
    fig(c, W/2, G, 400, blend(blend(STAND, UP, ease(seg(t, 28.7, 29.1))), KNEEL, ease(seg(t, 31.3, 31.8))), eyes='sad' if br > 0 else 'ok')
    if br < 0:
        sh = 5*math.sin(t*70)*seg(t, 30.4, 31.28); lv = seg(t, 28.75, 29.05)
        rr(c, x-340+sh, y-85, 680, 170, 26, (.06, .06, .09), WHITE, 7, lv); text(c, 'PROMESSA', x+sh, y+40, 112, WHITE, lv)
        n = int(7*seg(t, 30.4, 31.2))
        for j in range(3):
            line(c, [(x-60+j*70+sh+(rnd(i, j)-.5)*90, y-85+i*170/6) for i in range(n+1)], RED, 5)
    else:
        for an, v, sp, s in SH:
            q = br; px = x+math.cos(an)*(90+520*v*(1-math.exp(-q*2.4))); py = min(G-8, y+math.sin(an)*(40+260*v*(1-math.exp(-q*3)))+620*q*q)
            c.save(); c.translate(px, py); c.rotate(sp*min(q, .9)+an); line(c, [(-s*.6, -s*.3), (s*.6, 0), (-s*.2, s*.5)], WHITE if s > 50 else RED, 6, close=True); c.restore()

def brick(c, x, y, w, h, s, rgb, a=1., sz=None):
    rr(c, x-w/2, y-h, w, h, 14, mix(BLACK, rgb, .16), rgb, 6, a); text(c, s, x, y-h/2+(sz or h*.42)*.36, sz or h*.42, rgb, a, maxw=w*.86)

def s8(c, t):
    floor(c, G)
    if t < 35.3:
        d = eout(seg(t, 32.9, 33.5)); cr = ease(seg(t, 34.6, 34.8)); by = lerp(700, 1080, d)+90*cr+4*math.sin(t*50)*(1-cr)*d
        fig(c, W/2, G, 400, blend(blend(STAND, CARRY, d), KNEEL, cr), eyes='sad'); brick(c, W/2, by, 760, 250, 'VIDA NOVA', RED, 1, 112)
        return
    # tijolos pequenos: um por dia
    halo(c, 700, G, 500, GOLD, .12+.12*seg(t, 37.2, 37.5)+.12*seg(t, 40, 40.3))
    for n, (a, b) in enumerate(((35.9, 37.2), (38.7, 40.0))):
        if t > a:
            k = ease(seg(t, a+.35, b)); x, y = lerp(660, 730, k), lerp(G-250, G-112*n, k**1.5)-90*math.sin(k*3.14)*(k < 1)
            brick(c, x, y, 300, 106, '10 MIN', GOLD, seg(t, a, a+.15)); burst(c, 730, G-112*n-50, seg(t, b, b+.7), GOLD, r=260)
            check(c, 960, G-112*n-54, 34, seg(t, b, b+.3))
    q = max(math.sin(3.14*ease(seg(t, a+.1, b+.2))) for a, b in ((35.9, 37.2), (38.7, 40.0)))
    fig(c, 340+110*q, G, 430, blend(STAND, dict(CARRY, a1=88, e1=8, a2=80, e2=8, lean=16, head=0, t1=30, k1=30), q), dir=1)

def s9(c, t):
    u = seg(t, 40.76, 43.9); p = 12*(1-(1-u)**1.35)
    sw, shh = 150, 88; fx, fy = p*sw, -(math.floor(p)+ease((p % 1)*1.6))*shh
    z = lerp(1.05, .8, ease(u)); sun = ease(seg(t, 41.5, 44))
    halo(c, 850, lerp(1500, 840, sun), 900, GOLD, .15+.35*sun); circle(c, 850, lerp(1700, 860, sun), 130, GOLD, .9*sun)
    c.save(); c.translate(W/2, 1330); c.scale(z, z); c.translate(-fx, -fy)
    for i in range(-3, 13):
        top = -i*shh; grow = back(seg(p, i-2.4, i-1.7)) if i > 2 else 1
        if grow <= 0: continue
        w = sw if i < 12 else 900
        for j in range(6 if i < 12 else 6): rr(c, i*sw-sw/2+3, top+j*shh+3+(1-grow)*300, w-6, shh-6, 10, mix(BLACK, GOLD, .13), GOLD, 4, max(0, .95-j*.17)*cl(grow))
        if i < 12: text(c, '10 MIN', i*sw, top+54+(1-grow)*300, 30, GOLD, cl(grow))
    top = seg(t, 43.75, 44.0); fig(c, fx, fy, 420, blend(walk(t, 3), UP, top), lift=40*math.sin(3.14*seg(t, 43.95, 44.35)), glow=.3); c.restore()
    burst(c, W/2, 1150, seg(t, 43.95, 44.8), GOLD, 40, 460, 12)

def s10(c, t):
    halo(c, W/2, 1150, 900, GOLD, .28+.1*seg(t, 46.8, 47)); floor(c, G, rgb=GOLD); k = ease(seg(t, 45.0, 45.6)); z = lerp(1.08, 1, eout(seg(t, 44.85, 45.5)))+.05*seg(t, 46, 50)
    c.save(); c.translate(W/2, 1200); c.scale(z, z); c.translate(-W/2, -1200)
    mirror(c, 730, G, 340, 620, GOLD); w = 5*math.sin(t*9)*(1-seg(t, 47.6, 48.2))
    p = blend(STAND, SHAKE, k); p = dict(p, e1=p['e1']+w*k)
    fig(c, 712, G-14, 470, p, GOLD, -1, glow=.3); r = fig(c, 392, G, 470, p)
    burst(c, W/2+10, 1160, seg(t, 46.8, 47.7), GOLD, 36, 380); c.restore()
    if t > 47.7: text(c, 'PROMETE 10 MINUTOS HOJE.', W/2, 1580, 46, WHITE, seg(t, 47.7, 48.1), 'ExtraBold')

SC = [(3.6, s1), (10.62, s2), (14.3, s3), (18.2, s4), (22.7, s5), (26, s6), (32.7, s7), (40.76, s8), (44.85, s9), (99, s10)]
def draw(c, t):
    bgfill(c); next(f for e, f in SC if t < e)(c, t); dust(c, t, rgb=GOLD if t > 35.3 else WHITE); draw_blocks(c, BL, t, 330)

def audio(path):
    m = Mix(DUR)
    for t, d, ch, g in ((0, 14.6, (55, 82.4, 130.8), .2), (13.8, 13, (51.9, 77.8, 123.5), .22), (25.6, 7.6, (49, 73.4, 116.5), .24), (32.6, 8.6, (65.4, 98, 164.8), .18), (40.4, 9.6, (65.4, 130.8, 196, 329.6), .26)): m.pad(ch, t, d, g)
    for q in CUTS: m.whoosh(q)
    for q in np.arange(.5, 13.2, .5): m.tick(q, .05)
    for q in np.arange(18.3, 26, .65): m.kick(q, .3)
    for q in np.arange(35.4, 40.7, .5): m.kick(q, .28)
    for i, q in enumerate(np.arange(40.8, 47, .25)): m.kick(q, .34) if i % 2 == 0 else m.tick(q, .06)
    for q, g in ((6.9, .6), (9.85, .6), (17.44, 1.), (19.2, .5), (20.42, .5), (22.16, .5), (31.28, 1.), (34.64, .8), (43.95, .8), (46.8, .9)): m.boom(q, g)
    m.riser(17.4, 1.6); m.riser(31.25, 1.2); m.riser(43.9, 3, .14); m.add(m.noise(.7)*np.exp(-np.arange(int(.7*SR))/SR*7), 31.28, .1)
    for q, f in ((37.2, 659), (40, 784), (43.95, 988), (46.8, 1319)): m.bell(q, f)
    m.save(path, D + '/audio/palavra.mp3', 1.25)
