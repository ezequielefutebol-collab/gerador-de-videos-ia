"""A CHAMA — sem narração. Motivação sai com a tocha; Constância, com uma lamparina."""
from engine import *
DUR = 33.
SHAKES = [(3.6, 10), (13.3, 20), (22.6, 18), (27.2, 26)]
FLASHES = [(6.6, .2), (10.4, .2), (12.2, .9), (15.4, .2), (22.6, .6), (27.2, 1.)]
G = 1400; TOWER = 7600
AMB, HOT = (1, .68, .2), (1, .3, .1)
def T(t0, t1, *rows): # letreiro com entrada escalonada
    k = [0]; out = []
    for r in rows:
        row = []
        for w in r.split():
            row.append((w.strip('*+'), t0 + .13*k[0], {'*': RED, '+': GOLD}.get(w[0], WHITE))); k[0] += 1
        out.append(row)
    return [t0, t1, out]
BL = [T(.25, 3.3, 'DOIS SAÍRAM', 'NO ESCURO.'), T(3.5, 6.5, 'UM TINHA', '*FOGO.'), T(6.8, 10.2, 'O OUTRO,', 'SÓ UMA +FAÍSCA.'),
      T(10.6, 12.1, 'TODO MUNDO', 'OLHOU PRO *FOGO.'), T(12.4, 15.2, 'ATÉ QUE', '*CHOVEU.'), T(15.7, 19.4, 'A FAÍSCA', 'ELE +PROTEGEU.'),
      T(20.3, 22.5, 'NÃO CORREU.', 'NÃO +PAROU.'), T(22.8, 25.3, 'E FAÍSCA', 'ACENDE +FOGO.'), T(27.3, 29.4, 'NINGUÉM CHEGA', 'NO *IMPULSO.'), T(29.6, 99, 'CHEGA QUEM', 'NÃO DEIXA', '+APAGAR.')]
STOP = 4300 # onde a motivação para

def xm(t):
    if t < 3.5: return 660
    if t < 13.3: return lerp(660, STOP, 1 - (1 - seg(t, 3.5, 13.3)) ** 1.25)
    return STOP if t < 24 else STOP + (TOWER - 330 - STOP) * ease(seg(t, 24, 27.0))
def xc(t):
    if t < 6.6: return 330 + 40 * max(0, t - 5)
    if t < 21.6: return lerp(394, STOP - 330, seg(t, 6.6, 21.6))
    return STOP - 330 if t < 24 else STOP - 330 + (TOWER - 620 - STOP + 330) * ease(seg(t, 24, 27.0))
def cam(t):
    if t < 3.6: return 500
    if t < 6.6: return lerp(500, xm(t) - 60, ease(seg(t, 3.6, 4.6)))
    if t < 10.4: return xc(t) + 90
    if t < 15.4: return xm(t) + (40 if t < 13 else 0)
    if t < 20.2: return xc(t) + 60
    if t < 24: return lerp(xc(t) + 60, STOP - 165, ease(seg(t, 20.2, 21.6)))
    return lerp(STOP - 165, TOWER - 250, ease(seg(t, 24, 27.0)))

def flame(c, x, y, s, t, rgb=HOT, sd=0):
    if s < 2: return
    halo(c, x, y - s*.4, s*5.5, rgb, .42 + .06*math.sin(t*17+sd))
    for q, cc in ((1, rgb), (.68, AMB), (.36, (1, .95, .75))):
        w, h = s*.5*q, s*1.7*q*(1+.1*math.sin(t*19+sd+q*4)); b = s*.22*math.sin(t*11+sd)*q
        c.new_path(); c.move_to(x, y+w*.9); c.curve_to(x-w*1.5, y+w*.6, x-w, y-h*.45, x+b, y-h); c.curve_to(x+w, y-h*.45, x+w*1.5, y+w*.6, x, y+w*.9); col(c, cc); c.fill()
    for i in range(int(s/6)):
        k = (t*1.1+rnd(i, sd)) % 1; circle(c, x+(rnd(i, 2)-.5)*s*1.6-s*1.2*k, y-s-s*3*k, 4*(1-k), AMB, 1-k)

def torch(c, h, s, t): line(c, [(h[0]-8, h[1]+34), (h[0]+16, h[1]-62)], (.42, .28, .2), 17); flame(c, h[0]+18, h[1]-72, s, t)

def lantern(c, h, s, t):
    x, y = h[0], h[1]+16; line(c, [h, (x, y+8)], GREY, 5)
    flame(c, x, y+58, s, t, AMB, 5); rr(c, x-26, y+8, 52, 72, 12, None, WHITE, 5); line(c, [(x-30, y+82), (x+30, y+82)], WHITE, 7)

def name(c, x, y, s, rgb, a=1.): text(c, s, x, y, 32, rgb, a, 'ExtraBold', edge=9)

def trees(c, cx, par, n0, shade, h):
    for i in range(int((cx*par-900)/n0), int((cx*par+900)/n0)+1):
        x = i*n0 + rnd(i, par)*n0*.6 - cx*par + W/2; hh = h*(.6+.6*rnd(i, 8)); w = 10+14*par
        line(c, [(x, G+6), (x+20*(rnd(i, 9)-.5), G-hh)], shade, w)
        for j in range(5):
            q = .35+.13*j; d = 1 if (i+j) % 2 else -1; yy = G-hh*q; line(c, [(x, yy), (x+d*hh*.17*(1.3-q), yy-hh*.1)], shade, w*.4)

def rain(c, t, k):
    c.set_line_cap(1)
    for i in range(int(150*k)):
        y = (rnd(i, 1)*2100 + t*(1500+700*rnd(i, 2))) % 2100 - 90; x = (rnd(i, 3)*1300 - t*190) % 1300 - 100
        line(c, [(x, y), (x-7, y+52)], (.62, .72, .95), 2.5, .16+.3*rnd(i, 4))
        if i % 4 == 0: q = (t*3+rnd(i)) % 1; line(c, [(x-9*q, G+20+rnd(i, 7)*200), (x+9*q, G+20+rnd(i, 7)*200)], WHITE, 2, .3*(1-q))

def tower(c, t):
    on = seg(t, 27.2, 27.5); x = TOWER+60; top = 880
    c.new_path(); c.move_to(x-105, G); c.line_to(x-62, top+130); c.line_to(x+62, top+130); c.line_to(x+105, G); c.close_path(); col(c, (.07, .075, .1)); c.fill_preserve(); col(c, WHITE, .85); c.set_line_width(6); c.stroke()
    for k in (.25, .55, .85): yy = lerp(top+130, G, k); w = lerp(62, 105, k); line(c, [(x-w, yy), (x+w, yy)], RED if on else DIM, 26)
    rr(c, x-84, top+108, 168, 24, 8, WHITE); rr(c, x-50, top, 100, 108, 10, mix((.05, .05, .07), AMB, on), WHITE, 6); c.move_to(x-68, top); c.line_to(x, top-70); c.line_to(x+68, top); c.close_path(); col(c, WHITE); c.fill()
    if on:
        halo(c, x, top+54, 950, AMB, .6*on)
        for s in (1, -1):
            an = math.pi*(s < 0) + .09*math.sin(t*.9) + .05*s; c.save(); c.translate(x, top+54); c.rotate(an); g = cairo.LinearGradient(0, 0, 1500, 0); g.add_color_stop_rgba(0, *AMB, .75*on); g.add_color_stop_rgba(1, *AMB, 0)
            c.set_source(g); c.move_to(0, -26); c.line_to(1500, -210); c.line_to(1500, 210); c.line_to(0, 26); c.fill(); c.restore()

def draw(c, t):
    dawn = ease(seg(t, 27.2, 29.5)); wet = seg(t, 10.9, 12.2)*(1-seg(t, 24.4, 26.2))
    bgfill(c, mix((.012, .012, .02), (.05, .03, .06), dawn), mix((.045, .05, .075), (.3, .13, .07), dawn))
    cx = cam(t); sh = mix((.05, .055, .075), (.12, .06, .06), dawn)
    if dawn: halo(c, 200, G, 900, AMB, .4*dawn)
    trees(c, cx, .35, 170, mix(sh, BLACK, .1), 760); trees(c, cx, .62, 270, mix(sh, BLACK, .55), 900)
    # chão com marcas para dar velocidade
    c.rectangle(-200, G, W+400, 800); col(c, mix((.02, .02, .03), (.09, .045, .04), dawn)); c.fill(); line(c, [(-200, G), (W+200, G)], WHITE, 4, .5)
    for i in range(int((cx-900)/130), int((cx+900)/130)+1): xx = i*130-cx+W/2; xx2 = (xx-W/2)*1.9+W/2; line(c, [(xx, G+34), (xx+46, G+34)], WHITE, 3, .16); line(c, [(xx2, G+130), (xx2+90, G+130)], WHITE, 4, .07)
    z = 1 + .14*ease(seg(t, 13.2, 15.2))*(t < 15.4) + .12*ease(seg(t, 15.4, 18.5))*(1-ease(seg(t, 19.6, 21))) + .1*ease(seg(t, 21.8, 22.6))*(1-ease(seg(t, 24, 25)))
    c.save(); c.translate(W/2, G); c.scale(z, z); c.translate(-cx, -G)
    tower(c, t); a, b = xm(t), xc(t)
    # --- motivação
    fs = 62*(1-seg(t, 11.6, 13.3)) if t < 20 else 58*back(seg(t, 22.6, 23.2)); dead = seg(t, 13.3, 13.9)*(1-seg(t, 22.8, 23.4))
    hold = dict(a1=104, e1=22)
    if t < 3.5: p = dict(STAND, **hold)
    elif t < 13.3: p = dict(blend(dict(STAND, **hold), run(t, 2.9), seg(t, 3.5, 3.8)), **hold)
    elif t < 22.7: p = blend(dict(STAND, **hold), dict(KNEEL, a1=40, e1=20), ease(seg(t, 13.6, 14.8))); p = blend(p, dict(KNEEL, a1=100, e1=20, head=0), ease(seg(t, 21.7, 22.3)))
    elif t < 24: p = blend(dict(KNEEL, a1=100, e1=20, head=0), dict(STAND, **hold), ease(seg(t, 23, 23.8)))
    else: p = dict(run(t, 2.5) if t < 26.9 else STAND, **hold)
    d = -1 if 21.3 < t < 23.9 else 1
    r = fig(c, a, G, 440, p, mix(mix(RED, WHITE, .06), (.36, .3, .36), dead), d, 'sad' if dead > .5 else 'ok' if t > 22 else 'mad', glow=.25*(1-dead))
    torch(c, r['h1'], fs, t)
    if 12.9 < t < 15.4:
        for i in range(9): q = ((t-12.9)*.8+rnd(i)*.4); circle(c, r['h1'][0]+18+math.sin(q*4+i)*26, r['h1'][1]-80-150*q, 10+24*q, GREY, .22*cl(1-q))
    name(c, a-28, r['head'][1]-84-(fs > 8)*0, 'MOTIVAÇÃO', RED if dead < .5 else GREY)
    # --- constância
    mv = 5 < t < 21.6; guard = seg(t, 15.4, 16.2)*(1-seg(t, 20.3, 21.2)); w = walk(t, 1.45, .9) if mv else run(t, 2.3) if 24.05 < t < 26.9 else STAND
    p = dict(w, a1=lerp(62, 50, guard), e1=lerp(18, 26, guard)); p = blend(p, dict(p, lean=19, head=12, a2=62, e2=36), guard)
    p = blend(p, dict(p, a1=84, e1=6, lean=8), ease(seg(t, 21.8, 22.5))*(1-seg(t, 23.4, 23.9)))
    r2 = fig(c, b, G, 440, p, WHITE, 1, glow=.2)
    lantern(c, r2['h1'], (15+3*math.sin(t*7)*guard)+5*seg(t, 22.6, 23), t)
    name(c, b, r2['head'][1]-84, 'CONSTÂNCIA', GOLD)
    if t > 22.5: burst(c, a-150, r['h1'][1]-60, seg(t, 22.6, 23.4), AMB, 30, 330)
    c.restore()
    if wet: rain(c, t, wet)
    dust(c, t, 30, AMB if t > 27 else WHITE); draw_blocks(c, BL, t, 330, 98)
    if t > 30.8: text(c, 'QUAL DOS DOIS É VOCÊ?', W/2, 1640, 50, WHITE, seg(t, 30.8, 31.3), 'ExtraBold')

def audio(path):
    m = Mix(DUR); n = lambda *a: a
    for t, d, ch, g in ((0, 7, (55, 110, 164.8), .22), (6.2, 5, (43.65, 87.3, 130.8), .22), (10.4, 5.4, (49, 98, 146.8), .24), (15, 7.8, (55, 110, 130.8), .24), (22.2, 5.3, (65.4, 130.8, 196), .24), (26.8, 6.2, (65.4, 130.8, 196, 261.6, 329.6), .32)): m.pad(ch, t, d, g)
    for q in np.arange(3.6, 6.6, .23): m.kick(q, .4)
    for i, q in enumerate(np.arange(6.6, 10.3, .69)): m.kick(q, .28); m.tick(q+.345)
    for q in np.arange(10.4, 13.2, .23): m.kick(q, .4)
    for i, q in enumerate(np.arange(15.5, 22, .69)): m.kick(q, .3); m.tick(q+.345)
    for q in np.arange(23.9, 27.1, .23): m.kick(q, .45)
    for i, q in enumerate(np.arange(27.3, 32.4, .46)): m.kick(q, .32)
    # melodia simples, que só completa quando a chama se espalha
    sc = [220, 261.6, 329.6, 293.7, 261.6, 220, 246.9, 261.6]
    for i, q in enumerate(np.arange(6.8, 22, .69)): m.bell(q, sc[i % 8]*2, .05) if not 10.3 < q < 15.4 else None
    for i, q in enumerate(np.arange(27.3, 32, .46)): m.bell(q, [523.3, 659.3, 784, 1046.5][i % 4], .08)
    q = np.arange(int(15.5*SR))/SR; m.add(m.noise(15.5, 5)*np.minimum(1, q/1.4)*np.minimum(1, (15.5-q)/2), 10.9, .028)
    x = m.noise(1.6, 40)*np.exp(-np.arange(int(1.6*SR))/SR*2.4); m.add(x, 12.25, .3)
    for q, g in ((3.6, .8), (12.2, .9), (13.3, .8), (22.6, .9), (27.2, 1.)): m.boom(q, g)
    for q in (6.6, 10.4, 15.4, 20.2, 24): m.whoosh(q)
    m.riser(22.55, 1.3); m.riser(27.15, 3, .16); m.bell(22.6, 880, .16); m.bell(27.2, 1046.5, .18); m.save(path)
