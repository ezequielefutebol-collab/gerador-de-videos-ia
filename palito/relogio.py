"""O RELÓGIO — narrado. Um minuto por dia não aparece; a distância de um ano, sim."""
import json, os
from engine import *
D = os.path.dirname(os.path.abspath(__file__))
WORDS = json.load(open(D + '/audio/relogio.json'))
DUR = 26.
SLIP = [.8, 1.6, 2.32]
MISS = [9.48, 11.04, 12.72]
CUTS = [6.56, 9.0, 13.49, 17.88, 21.16]
SHAKES = [(q, 12) for q in SLIP] + [(5.52, 26), (8.24, 34)] + [(q, 18) for q in MISS] + [(15.44, 20), (20.4, 26), (22.24, 16)]
FLASHES = [(q, .22) for q in CUTS] + [(8.24, .8), (20.4, .8)]
BL = blocks([(None, 'Esse relógio | *atrasa um minuto | por dia.'), (4.1, 'Ninguém | *percebe.'), (None, 'Em um ano, | ele erra | *seis *horas.'),
    (None, 'Agora troca | o relógio...'), (9.0, '*por *você.'), (None, 'Um treino | *pulado.'), (None, 'Uma página | *não *lida.'), (13.45, 'Um “amanhã | *eu *faço”.'),
    (14.98, 'Parece só | um minuto.'), (None, 'Mas olha a | *distância'), (17.85, 'até quem você | +queria +ser.'),
    (None, 'A boa notícia?'), (21.12, 'O ponteiro | também anda | +pra +frente.'), (22.9, 'Acerta | +um +minuto | hoje.'), (None, 'Qual vai ser | o +seu?')], WORDS)
BL[0][0] = -1.
BL[0][2] = [[(w, ts - 1.5 if ts < 1 else ts, q) for w, ts, q in row] for row in BL[0][2]]  # gancho legível já no primeiro quadro
G = 1500

def clock(c, x, y, r, mn, rgb=WHITE, hand=RED, num=True, a=1.):
    """mn = minutos mostrados desde 0h"""
    halo(c, x, y, r*1.9, hand, .22*a); circle(c, x, y, r, (.045, .047, .06), a); circle(c, x, y, r, rgb, a, r*.06)
    for i in range(12 if num else 4):
        q = i/(12 if num else 4)*6.2832; k = .8 if num and i % 3 else .72
        line(c, [(x+math.sin(q)*r*k, y-math.cos(q)*r*k), (x+math.sin(q)*r*.88, y-math.cos(q)*r*.88)], rgb, r*.035, .8*a)
    for ang, l, w, h in ((mn/720, .45, .075, rgb), (mn/60, .7, .05, hand)):
        q = ang*6.2832; line(c, [(x, y), (x+math.sin(q)*r*l, y-math.cos(q)*r*l)], h, r*w, a)
    circle(c, x, y, r*.07, hand, a)

def pop(c, s, x, y, k, rgb, size=64):
    if 0 < k < 1: text(c, s, x, y-90*eout(k), size, rgb, min(1, k*8)*(1-seg(k, .7, 1)), edge=12)

def s1(c, t):  # o relógio que escorrega para trás
    year = ease(seg(t, 4.16, 5.8)); mn = 10*60+10 - sum(back(seg(t, q, q+.16)) for q in SLIP) *2.2 - 365*year
    z = 1+.05*seg(t, 0, 4)+.05*back(seg(t, 5.52, 5.8)); c.save(); c.translate(W/2, 1020); c.scale(z, z); clock(c, 0, 0, 235, mn); c.restore()
    floor(c, G); n = max(1, sum(t >= q for q in SLIP)); day = late = int(lerp(n, 365, year))
    rr(c, 560, 1335, 380, 120, 26, (.05, .05, .07), mix(GREY, RED, year), 5)
    text(c, f'DIA {day}', 590, 1383, 40, GREY, 1, 'ExtraBold', 0)
    text(c, f'−{late} MIN' if late < 60 else f'−{late//60}h{late%60:02d}', 590, 1436, 50, RED, 1, align=0)
    p = blend(STAND, dict(STAND, head=-16, a1=12), 1); p = blend(p, dict(STAND, head=-14, a1=140, e1=60, a2=-140, e2=-60), seg(t, 5.5, 5.75))
    fig(c, 270, G, 270, p, eyes='sad' if t > 5.5 else 'ok')
    for q in SLIP: pop(c, '−1', 850, 960, seg(t, q, q+.75), RED, 80)

def s2(c, t):  # o relógio vira a cabeça do boneco
    floor(c, G); k = ease(seg(t, 7.3, 8.24)); hit = t >= 8.24
    p = blend(STAND, dict(STAND, a1=30, e1=70, a2=-30, e2=-20), seg(t, 8.24, 8.4))
    r = fig(c, W/2, G, 640, p, eyes=None if k > .8 else 'ok', glow=.15); x, y = r['head']
    clock(c, lerp(W/2, x, k), lerp(900, y, k) if k > 0 else 900, lerp(150, 92, k), 600-60*(t-6.5)*(1+2*k), num=k < .6, a=seg(t, 6.56, 6.8))
    burst(c, x, y, seg(t, 8.24, 8.95), RED, 34, 330, 12)

def pair(c, t, gap, h, gold=1., you=WHITE, x0=230, sad=0., eyes='ok'):
    a = fig(c, x0+gap, G, h, walk(t, 1.7), GOLD, glow=.3, a=gold)
    b = fig(c, x0, G, h, blend(walk(t, 1.7), dict(SAD, t1=5, k1=2), sad), you, eyes=eyes)
    return a, b

def road(c, t, v=230):
    floor(c, G, grid=.02)
    for i in range(-2, 12): x = i*160 - (t*v) % 160; line(c, [(x, G+38), (x+70, G+38)], WHITE, 5, .22)

def s3(c, t):  # cada falta abre a distância
    road(c, t); n = sum(eout(seg(t, q, q+.6)) for q in MISS); st = max([1-seg(t, q, q+.55) for q in MISS if t >= q] or [0])
    a, b = pair(c, t, 150+n*165, 380, you=mix(WHITE, GREY, n*.16), sad=st, eyes='sad' if n > .5 else 'ok')
    text(c, 'VOCÊ', b['head'][0], b['head'][1]-75, 36, WHITE, .9, 'ExtraBold')
    if n > .6: text(c, 'QUEM VOCÊ QUERIA SER', min(a['head'][0]+60, 790), a['head'][1]-75, 36, GOLD, seg(n, 1.2, 1.7), 'ExtraBold')
    for q in MISS: pop(c, '−1 MIN', b['head'][0]+20, b['head'][1]-130, seg(t, q, q+1.1), RED, 62)

def s4(c, t):  # a câmera abre e mostra o tamanho do buraco
    k = ease(seg(t, 15., 16.6)); h = lerp(380, 170, k); gap = lerp(560, 760, k); g = lerp(G, 1330, k)
    c.save(); c.translate(0, g-G); road(c, t, 110)
    a, b = pair(c, t, gap, h, you=mix(WHITE, GREY, .4), x0=lerp(230, 160, k), sad=k, eyes='sad'); c.restore()
    if k > .05:
        y = g+110; x0, x1 = b['hip'][0], a['hip'][0]; line(c, [(x0, y), (x1, y)], RED, 7); line(c, [(x0, y-24), (x0, y+24)], RED, 7); line(c, [(x1, y-24), (x1, y+24)], RED, 7)
        for i in range(1, 36): x = x0+i*((x1-x0)/36); line(c, [(x, y-10), (x, y+10)], RED, 3, .7) if x < x1 else None
        text(c, f'{int(365*k)} DIAS DE “SÓ UM MINUTO”', W/2, y+95, 44, RED, seg(k, .1, .3), maxw=900)

def s5(c, t):  # o ponteiro volta a andar
    k = ease(seg(t, 19., 20.4)); on = t >= 20.4; rgb = mix(RED, GOLD, k*1.2); floor(c, G, rgb=mix(WHITE, GOLD, k))
    halo(c, W/2, 1030, 720, GOLD, .28*k); z = 1+.08*back(seg(t, 20.4, 20.7)); c.save(); c.translate(W/2, 1030); c.scale(z, z)
    clock(c, 0, 0, 215, 235+365*k+(6*(t-20.4) if on else 0), hand=rgb); c.restore(); burst(c, W/2, 1030, seg(t, 20.4, 21.15), GOLD, 44, 480, 13)
    j = abs(math.sin((t-20.4)*7))*34 if on else 0
    fig(c, 270, G, 270, blend(dict(STAND, head=-16), UP, seg(t, 20.3, 20.5)), mix(WHITE, GOLD, k*.6), lift=j)

def s6(c, t):  # recuperando um minuto por vez
    halo(c, W/2, 1300, 800, GOLD, .22); road(c, t, 300); k = seg(t, 21.3, 24.6)
    a = fig(c, 850-170*0, G, 380, walk(t, 1.7), GOLD, glow=.3); x = lerp(190, 640, ease(k)); b = fig(c, x, G, 380, run(t, 2.5) if k < 1 else walk(t, 1.7), mix(WHITE, GOLD, k*.55))
    for q in (21.84, 22.6, 23.4, 24.2): pop(c, '+1 MIN', b['head'][0], b['head'][1]-70, seg(t, q, q+.8), GOLD, 62)
    if t > 24.1: text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1600, 46, WHITE, seg(t, 24.1, 24.4), 'ExtraBold')

def draw(c, t):
    warm = seg(t, 19, 20.4); bgfill(c, mid=mix((.05, .052, .068), (.13, .085, .02), warm)); i = sum(t >= q for q in CUTS); t0 = ([0]+CUTS)[i]
    z = lerp(1.07, 1, eout(seg(t, t0, t0+.35))) if i else 1; c.save(); c.translate(W/2, 1200); c.scale(z, z); c.translate(-W/2, -1200)
    (s1, s2, s3, s4, s5, s6)[i](c, t); c.restore(); dust(c, t, 40, mix(WHITE, GOLD, warm)); draw_blocks(c, BL, t, 320, 92)

def audio(path):
    m = Mix(DUR)
    for t, d, ch, g in ((0, 9.4, (55, 82.4, 130.8), .16), (8.6, 9.6, (43.7, 65.4, 103.8), .18), (17.6, 8.4, (65.4, 130.8, 164.8, 196), .22)): m.pad(ch, t, d, g)
    for i, q in enumerate(np.arange(0, 19, .5)): m.tick(q, .09 if i % 2 else .06)          # tique-taque
    for i, q in enumerate(np.arange(20.4, 25.6, .25)): m.tick(q, .05)
    for q in SLIP: m.kick(q, .4); m.add(m.tone(196, .25, .08), q, .1)
    m.riser(5.52, 1.4, .1); m.boom(5.52, .8); m.riser(8.24, 1.2, .1); m.boom(8.24, .9)
    for q in CUTS: m.whoosh(q, .45, .07)
    for q in MISS: m.boom(q, .6); m.add(m.tone(155, .4, .12), q, .12)
    m.boom(15.44, .8); m.riser(20.4, 1.5, .13); m.boom(20.4, .9); m.bell(20.4, 784, .14)
    for i, q in enumerate((21.84, 22.6, 23.4, 24.2)): m.bell(q, (523.3, 587.3, 659.3, 784)[i], .09)
    for q in np.arange(20.9, 25, .5): m.kick(q, .3)
    m.save(path, D + '/audio/relogio.mp3', 1.)
