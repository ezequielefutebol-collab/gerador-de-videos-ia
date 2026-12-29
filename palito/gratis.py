"""TRINTA DIAS GRÁTIS — narrado. A assinatura esquecida: o grátis era a isca. Tempos das cenas em segundos da narração original."""
from naos import *
import tempo
R = .88; DUR = 39.8; WORDS = tempo.palavras('gratis', R); old, inv = tempo.mapa([(0, 0), (60, 60)], R)
B, C, E, F = 7.96, 15.8, 25.8, 28.66
SHAKES = [(2.8, 14), (4.9, 12), (9.5, 26), (14.72, 14), (22.04, 28), (27.92, 36)]; FLASHES = [(2.8, .3), (9.5, .4), (C, .2), (22.04, .5), (27.92, .8), (F, .2)]
SHAKES = [(inv(q), a) for q, a in SHAKES]; FLASHES = [(inv(q), a) for q, a in FLASHES]
BL = blocks([(None, x) for x in ('Trinta dias | +grátis.', 'Ele nem pensou: | +clicou.', 'Só precisava | colocar o *cartão.', 'Usou por | +dois +dias.', 'E *esqueceu.', 'No dia trinta e um, | saíram *quarenta *reais | da conta.', 'Ele viu | e pensou:', '+amanhã | eu cancelo.', 'Mas amanhã, ele | *esqueceu *de *novo.',
    'Passou | um mês.', 'Passaram | seis.', 'Passou um | *ano *inteiro.', 'Doze vezes | quarenta:', '*quatrocentos | *e *oitenta *reais.', 'Por +dois +dias | de uso.', 'O grátis não era | o +presente.', 'Era a | *isca.', 'Hoje, abre a | +fatura do seu cartão.', 'Qual assinatura | você *nem *lembrava | que tinha?')], WORDS)
BL[0][0] = -1.; BL[0][2] = [[(w, ts - 3, q) for w, ts, q in r] for r in BL[0][2]]
def cartao(c, x, y, s, rot=0, a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rr(c, -80, -50, 160, 100, 14, mix(BLUE, BLACK, .45), WHITE, 5, a); rr(c, -80, -28, 160, 20, 1, BLACK, a=a); rr(c, -62, 10, 34, 24, 5, GOLD, a=a); c.restore()
def fone(c, x, y, t):
    off = seg(t, 7.1, 7.5); halo(c, x, y, 470, GOLD, .28 * (1 - off)); rr(c, x - 190, y - 330, 380, 660, 46, (.05, .05, .07), mix(WHITE, GREY, off), 9); rr(c, x - 45, y - 312, 90, 16, 8, GREY)
    if t < 5.3:
        text(c, '30 DIAS', x, y - 130, 84, WHITE); text(c, 'GRÁTIS', x, y - 40, 84, GOLD); k = math.sin(math.pi * seg(t, 2.68, 3.0)); on = seg(t, 2.8, 2.95)
        c.save(); c.translate(x, y + 130); c.scale(1 - .12 * k, 1 - .12 * k); rr(c, -145, -50, 290, 100, 50, mix((.05, .05, .07), GOLD, on), GOLD, 7); text(c, 'COMEÇAR' if t < 3.4 else 'CARTÃO?', 0, 17, 46, mix(GOLD, BLACK, on)); c.restore()
    else:
        a = 1 - .75 * off; circle(c, x, y - 60, 92, GOLD, a, 9); c.new_path(); c.move_to(x - 28, y - 108); c.line_to(x + 54, y - 60); c.line_to(x - 28, y - 12); c.close_path(); col(c, GOLD, a); c.fill()
        text(c, 'DIA 1' if t < 6.1 else 'DIA 2', x, y + 130, 76, WHITE, a); burst(c, x + 0, y, seg(t, 5.3, 5.9), GOLD, 24, 330, 9)
def s1(c, t):
    floor(c, G); fone(c, 770, 1080, t); go = ease(seg(t, 7.15, 7.5)); p = blend(STAND, dict(STAND, a1=112, e1=6, lean=4), ease(seg(t, 2.3, 2.7)) * (1 - ease(seg(t, 3.1, 3.4))))
    p = blend(p, dict(STAND, a1=86, e1=20, lean=2), ease(seg(t, 3.5, 3.9)) * (1 - ease(seg(t, 5.2, 5.6))))
    if t > 7.3: p = walk(t, 1.6, .9)
    r = fig(c, 290 - 260 * seg(t, 7.3, 8.2), G, 500, p, dir=-1 if t > 7.25 else 1, eyes='ok')
    if 3.6 < t < 5.3: q = ease(seg(t, 4.45, 4.95)); X, Y = r['h1']; cartao(c, lerp(X + 40, 770, q), lerp(Y - 30, 1210, q) - 120 * math.sin(q * 3.14), back(seg(t, 3.6, 3.9)) * (1 - .4 * q) + .01, -.15 + .3 * q, 1 - seg(t, 4.95, 5.2))
def folha(c, x, y, s, top, big, rgb=RED, k=1.):
    c.save(); c.translate(x, y); z = s * max(.01, back(k)); c.scale(z, z); rr(c, -150, -160, 300, 320, 28, (.06, .06, .08), WHITE, 8); rr(c, -150, -160, 300, 88, 28, rgb, WHITE, 8); text(c, top, 0, -98, 52, WHITE); text(c, big, 0, 88, 150, WHITE, maxw=260); c.restore()
def s2(c, t):
    floor(c, G); halo(c, 760, 1100, 480, RED, .2 * seg(t, 9, 9.6)); nx = seg(t, 13.7, 14.0); folha(c, 780, 960, 1.05, 'DIA', '31' if nx < .5 else '1', RED, seg(t, 8.0, 8.3) if nx <= 0 else abs(1 - 2 * nx) * .6 + .4)
    see = ease(seg(t, 11.1, 11.4)); f = ease(seg(t, 14.5, 14.8)); p = blend(STAND, dict(STAND, a1=62, e1=88, head=-4), see * (1 - f)); p = blend(p, SAD, .5 * f)
    fig(c, 290, G, 500, p, eyes='sad' if 9.2 < t < 11.8 else 'closed' if t > 14.6 else 'ok')
    for i in range(8):
        q = seg(t, 9.04 + i * .07, 9.7 + i * .07)
        if q < 1: x = 700 + (i % 4) * 92; y = G - 24 * (1 + i // 4); rr(c, x - 44 + 500 * q * q, y - 420 * math.sin(q * 2.2), 88, 21, 9, mix(GOLD, RED, q), mix(GOLD, BLACK, .5), 3, 1 - seg(q, .75, 1))
    tag(c, '– R$ 40', 780, 1270, RED, seg(t, 9.5, 9.75), 76); balloon(c, 'AMANHÃ|EU CANCELO', 330, 800, GOLD, seg(t, 12.4, 12.65) * (1 - seg(t, 14.4, 14.6)), 52, 1); tag(c, 'ESQUECEU DE NOVO', 540, 1625, RED, seg(t, 14.72, 14.95), 54)
def s3(c, t):
    floor(c, G); n = 0; at = [16.4, 17.3, 17.42, 17.54, 17.66, 17.84, 18.7, 18.86, 19.02, 19.18, 19.34, 19.6]; mes = 'JAN FEV MAR ABR MAI JUN JUL AGO SET OUT NOV DEZ'.split(); halo(c, 540, 950, 700, RED, .2 * seg(t, 16, 20))
    for i, q in enumerate(at):
        x = 180 + 240 * (i % 4); y = 770 + 160 * (i // 4); k = seg(t, q, q + .2); n += t >= q; rr(c, x - 104, y - 66, 208, 132, 20, mix((.05, .05, .07), RED, .4 * k), mix(DIM, RED, k), 6); text(c, mes[i], x, y - 16, 38, mix(GREY, WHITE, k), 1, 'ExtraBold'); text(c, '– R$ 40', x, y + 38, 44, WHITE, k)
        c.new_path(); burst(c, x, y, seg(t, q, q + .5), RED, 10, 110, 7)
    fig(c, 190, G, 275, blend(STAND, SAD, seg(t, 17, 20)), eyes='ok' if t < 17.5 else 'sad'); s = '12 × R$ 40' if 20.5 < t < 22.04 else f'R$ {40 * n}'
    k = seg(t, 22.04, 22.3); tag(c, s, 660, 1370, RED, seg(t, 16.4, 16.6) if t < 22.04 else .5 + .5 * k, 84 if t < 22.04 else 112); tag(c, 'USOU SÓ 2 DIAS', 660, 1620, GOLD, seg(t, 24.32, 24.55), 54)
def s4(c, t):
    g = seg(t, 27.92, 28.1); floor(c, G, rgb=mix(WHITE, RED, g)); sw = math.sin(t * 2.6) * 26; x, y = 700 + sw, 1060 - 40 * g; rgb = mix(GOLD, RED, g); halo(c, x, y, 480, rgb, .4); line(c, [(700, 610), (x, y - 128)], WHITE, 5, .8)
    r = fig(c, 280, G, 500, blend(dict(STAND, a1=124, e1=8, lean=8), dict(STAND, a1=150, e1=20, a2=160, lean=-12), ease(g)), eyes='ok' if g < .5 else 'sad')
    rr(c, x - 125, y - 70, 250, 190, 14, mix(rgb, BLACK, .5), rgb, 8); rr(c, x - 145, y - 118, 290, 62, 12, mix(rgb, BLACK, .3), rgb, 8); rr(c, x - 20, y - 118, 40, 238, 2, rgb); text(c, 'GRÁTIS', x, y + 48, 58, WHITE, 1 - g, edge=14)
    if g < 1: [circle(c, x + d * 44, y - 142, 32, rgb, 1 - g, 11) for d in (-1, 1)]
    if g > 0: a = eout(g); line(c, [(x, y - 118), (x, y + 200)], WHITE, 17, a); c.new_path(); c.arc(x - 68, y + 200, 68, 0, math.pi); col(c, WHITE, a); c.set_line_width(17); c.stroke(); line(c, [(x - 136, y + 200), (x - 136, y + 150), (x - 104, y + 182)], WHITE, 13, a); burst(c, x, y, seg(t, 27.92, 28.6), RED, 36, 460, 11)
def s5(c, t):
    floor(c, G); halo(c, 720, 1080, 560, GOLD, .16); k = eout(seg(t, F, F + .5)); h = 640 * max(.02, k); rr(c, 480, 770, 500, h, 16, (.93, .93, .96), WHITE, 5); fig(c, 230, G, 480, dict(STAND, a1=84, e1=30, lean=3, head=6), eyes='ok' if t < 31 else 'sad')
    if k > .95: text(c, 'FATURA', 730, 850, 62, BLACK)
    for i, (a, b) in enumerate((('FILMES', '30'), ('MÚSICA', '20'), ('FOTOS', '40'), ('TREINO', '60'), ('??????', '40'))):
        y = 945 + i * 98; q = seg(t, 29.2 + i * .22, 29.4 + i * .22); u = i == 4 or i == 2; w = seg(t, 32.0 + .1 * i, 32.3 + .1 * i) if u else 0
        if w: rr(c, 496, y - 58, 468, 82, 12, RED, a=w)
        z = mix(BLACK, WHITE, w); text(c, a, 520, y, 48, z, q, 'ExtraBold', 0); text(c, 'R$ ' + b, 944, y, 48, z, q, 'ExtraBold', 1)
    text(c, 'CONTA NOS COMENTÁRIOS', W/2, 1650, 46, WHITE, seg(t, 33.0, 33.3), 'ExtraBold')
def draw(c, T):
    t = old(T); red = max(seg(t, 9, 10) * (t < C), seg(t, 17, 20) * (C <= t < E), t >= 27.92 and t < F); bgfill(c, mid=mix((.05, .052, .068), (.11, .03, .045), red)); (s1 if t < B else s2 if t < C else s3 if t < E else s4 if t < F else s5)(c, t); dust(c, T, 36); draw_blocks(c, BL, T, 290, 86)
def audio(path):
    m = tempo.M(DUR, inv); m.tick(2.8, .3); m.bell(2.85, 988, .1); m.whoosh(4.7, .4, .12); m.bell(5.3, 784, .08); m.whoosh(7.5, .5, .1); m.boom(9.5, .7); [m.bell(9.1 + i * .07, 1400 - 80 * i, .04) for i in range(8)]
    m.kick(13.85, .4); m.boom(14.72, .45); [m.kick(q, .55) for q in (16.4, 17.3, 17.42, 17.54, 17.66, 17.84, 18.7, 18.86, 19.02, 19.18, 19.34, 19.6)]; m.riser(22.04, .8, .1); m.boom(22.04, .8); m.riser(27.92, 1., .12); m.boom(27.92, .9); [m.tick(29.2 + i * .22, .12) for i in range(5)]; m.kick(32.2, .5); m.save(path, D + '/audio/gratis.mp3', 1.)
