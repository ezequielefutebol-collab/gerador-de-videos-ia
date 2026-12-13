#!/usr/bin/env python3
"""Cenas de produto para o motor de vídeos curtos (engine.py da skill video-curto).

Uso:
  python3 produto_scenes.py roteiro.json saida.mp4 [--still I T frame.png] [--voice narracao.mp3]

Acrescenta ao motor:
  - accent "red"
  - ícones "dumbbell" e "drop"
  - cena "product_hook": pote entra voando com brilho, manchete e selo de preço
  - cena "product_offer": pote + cartão com nota, vendidos, preço contando e custo por dose
  - cena "end" com campo opcional "image" (mostra o produto no lugar do logo)
"""
import os, sys, math
sys.path.insert(0, os.environ.get('ENGINE_DIR', '/home/claude/engine'))
import engine as E
from engine import (patch, rrect, circle, line, comp, shadow, soft_glow, kline, words, pill, background,
                    eout, ease, einout, pop, seg, lerp, cl, rgba, font, P, WHITE, GREY, DIM, S)
from PIL import Image, ImageDraw, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
E.ACCENTS['red'] = ((240, 64, 52), (255, 150, 135), (70, 18, 16), (150, 28, 22))
_IMG = {}


def product(path, height):
    """Product image (RGBA) resized to `height` design px, with a faint light rim so a black jar reads on a dark bg."""
    k = (path, int(height))
    if k not in _IMG:
        im = Image.open(path if os.path.isabs(path) else os.path.join(HERE, path)).convert('RGBA')
        h = int(height * S); w = int(im.width * h / im.height)
        im = im.resize((w, h), Image.LANCZOS)
        pad = int(30 * S)
        out = Image.new('RGBA', (w + 2 * pad, h + 2 * pad), (0, 0, 0, 0))
        rim = Image.new('RGBA', im.size, (255, 255, 255, 0))
        rim.putalpha(im.getchannel('A').point(lambda v: int(v * 0.35)))
        out.alpha_composite(rim.filter(ImageFilter.GaussianBlur(6 * S)), (pad, pad))
        out.alpha_composite(im, (pad, pad))
        _IMG[k] = out
    return _IMG[k]


def star(d, cx, cy, r, col):
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = r if i % 2 == 0 else r * 0.45
        pts += [(cx + math.cos(a) * rr) * S, (cy + math.sin(a) * rr) * S]
    d.polygon(pts, fill=col)


_icon = E.icon


def icon(d, kind, cx, cy, t, active, s=1.0):
    col = E.ACC if active else GREY
    k = s
    if kind == 'dumbbell':
        lift = (math.sin(t * 6) * 5 * k) if active else 0
        y = cy - lift
        line(d, [(cx - 22 * k, y), (cx + 22 * k, y)], col, 5 * k)
        for sx in (-1, 1):
            rrect(d, cx + sx * 22 * k - 5 * k, y - 16 * k, cx + sx * 22 * k + 5 * k, y + 16 * k, 3 * k, fill=col)
            rrect(d, cx + sx * 31 * k - 4 * k, y - 10 * k, cx + sx * 31 * k + 4 * k, y + 10 * k, 3 * k, fill=col)
    elif kind == 'drop':
        r = 15 * k * (1 + (0.08 * math.sin(t * 7) if active else 0))
        circle(d, cx, cy + 6 * k, r, fill=col)
        d.polygon(P(cx - r * 0.93, cy + 6 * k - r * 0.38, cx, cy - 24 * k, cx + r * 0.93, cy + 6 * k - r * 0.38), fill=col)
    else:
        _icon(d, kind, cx, cy, t, active, s)


E.icon = icon


def sc_product_hook(sc, t, D):
    """Pote voa para o centro com brilho; manchete em cima; selo de preço pula do lado."""
    c = background(t)
    u = eout(seg(t, 0.0, 0.9))
    sc_ = lerp(0.35, 1.0, u) * (1 + 0.025 * math.sin(t * 2.2))
    rot = lerp(-18, 0, u) + math.sin(t * 1.6) * 1.5
    cy = lerp(1350, 1080, u) + math.sin(t * 2) * 8
    soft_glow(c, 540, cy, 340 * u, E.ACC, 0.55 * u)
    im = product(sc.get('image', 'produto.png'), 760).rotate(rot, Image.BICUBIC, expand=True)
    shadow(c, 540, cy + 60, 520 * sc_, 640 * sc_, 60, a=0.6 * u, blur=60)
    comp(c, im, 540, cy, alpha=min(1, u * 2), blur=(1 - u) * 8, scale=sc_)
    # flash ring on landing
    q = seg(t, 0.75, 1.4)
    if 0 < q < 1:
        lay, dl = patch(1000, 1000)
        circle(dl, 500, 500, 260 + 220 * eout(q), outline=rgba(E.ACC2, (1 - q) * 0.7), width=6)
        comp(c, lay, 540, cy)
    kline(c, 540, 330, words(sc.get('line1', ''), 74, WHITE, 'Bold'), t, 0.15, per=0.09, size=74)
    kline(c, 540, 430, words(sc.get('line2', ''), 84, E.ACC, 'Bold'), t, 0.15 + 0.09 * len(sc.get('line1', '').split()), per=0.1, size=84)
    if sc.get('price'):
        pa = pop(seg(t, 1.0, 1.45))
        if pa > 0.02:
            f = font(50, 'Bold')
            tw = f.getlength(sc['price']) / S + 70
            tag, dt = patch(tw + 20, 110)
            rrect(dt, 10, 10, tw + 10, 100, 45, fill=E.ACC)
            dt.text(P(10 + tw / 2, 55), sc['price'], font=f, fill=WHITE, anchor='mm')
            comp(c, tag.rotate(8 + math.sin(t * 4) * 2, Image.BICUBIC, expand=True), 790, cy - 330, scale=pa)
    return c, (540, 960, lerp(1.0, 1.07, einout(seg(t, 0.6, D))))


def sc_product_offer(sc, t, D):
    """Pote em cima; cartão com nota, vendidos, preço contando e custo por dose."""
    c = background(30 + t)
    u = eout(seg(t, 0.0, 0.6))
    py = 640 + math.sin(t * 2) * 8
    soft_glow(c, 540, py, 260 * u, E.ACC, 0.45 * u)
    im = product(sc.get('image', 'produto.png'), 560)
    comp(c, im, 540, py + (1 - u) * 60, alpha=u, scale=lerp(0.85, 1.0, u))
    if sc.get('badge'):
        ba = pop(seg(t, 0.5, 0.95))
        if ba > 0.02:
            f = font(40, 'Bold')
            bw = f.getlength(sc['badge']) / S + 60
            b, db = patch(bw, 84)
            rrect(db, 0, 0, bw, 84, 42, fill=rgba(E.ACCBG), outline=rgba(E.ACC), width=2)
            db.text(P(bw / 2, 42), sc['badge'], font=f, fill=E.ACC2, anchor='mm')
            comp(c, b, 270, py - 230, scale=ba)
    ca = eout(seg(t, 0.35, 0.95))
    if ca > 0:
        cw_, ch_ = 900, 600
        card, d = patch(cw_, ch_)
        rrect(d, 0, 0, cw_, ch_, 44, fill=(24, 25, 27, 250), outline=(52, 54, 58, 255), width=2)
        d.text(P(48, 70), sc.get('title', ''), font=font(36, 'SemiBold'), fill=WHITE, anchor='lm')
        # rating
        ra = eout(seg(t, 0.9, 1.4))
        rating = float(sc.get('rating', 0))
        for i in range(5):
            sa = pop(seg(t, 0.9 + i * 0.08, 1.25 + i * 0.08))
            if sa > 0.02:
                star(d, 66 + i * 50, 150, 20 * sa, (255, 196, 60))
        d.text(P(330, 150), f"{rating:.1f}".replace('.', ','), font=font(40, 'Bold'), fill=rgba(WHITE, ra), anchor='lm')
        d.text(P(cw_ - 48, 150), sc.get('sold', ''), font=font(30, 'SemiBold'), fill=rgba(GREY, ra), anchor='rm')
        line(d, [(48, 215), (cw_ - 48, 215)], (52, 54, 58), 2)
        # price counting
        pv = float(sc.get('price', 0)) * eout(seg(t, 1.3, 2.6))
        reais, cents = f"{pv:.2f}".split('.')
        d.text(P(48, 300), 'por apenas', font=font(26, 'Medium', False), fill=GREY, anchor='lm')
        fb = font(150, 'Bold')
        d.text(P(130, 470), reais, font=fb, fill=WHITE, anchor='ls')
        d.text(P(48, 470), 'R$', font=font(56, 'SemiBold'), fill=GREY, anchor='ls')
        d.text(P(134 + fb.getlength(reais) / S, 470), ',' + cents, font=font(70, 'SemiBold'), fill=WHITE, anchor='ls')
        # per-dose pill
        da = eout(seg(t, 2.8, 3.3))
        if da > 0 and sc.get('per_dose'):
            f = font(32, 'Bold')
            txt = sc['per_dose']
            pw = f.getlength(txt) / S + 60
            rrect(d, 48, 510, 48 + pw, 570, 30, fill=rgba(E.ACCBG, da), outline=rgba(E.ACC, da), width=2)
            d.text(P(48 + pw / 2, 540), txt, font=f, fill=rgba(E.ACC2, da), anchor='mm')
        shadow(c, 540, 1300, cw_, ch_, 44, a=0.7 * ca, blur=50)
        comp(c, card, 540, 1300 + (1 - ca) * 50, alpha=ca, blur=(1 - ca) * 10, scale=lerp(0.92, 1.0, ca))
    return c, (540, 960, lerp(1.0, 1.05, einout(seg(t, 0.3, D))))


_end = E.sc_end
_logo = E.logo


def sc_end(sc, t, D):
    if not sc.get('image'):
        return _end(sc, t, D)
    E.logo = lambda *a, **k: None
    try:
        c, cam = _end(sc, t, D)
    finally:
        E.logo = _logo
    s = pop(seg(t, 0.0, 0.45))
    comp(c, product(sc['image'], 300), 540, 720 + math.sin(t * 2) * 6, alpha=min(1, s * 2), scale=max(0.05, s))
    return c, cam


E.SCENE_FN.update({'product_hook': sc_product_hook, 'product_offer': sc_product_offer, 'end': sc_end})
_dur = E.scene_dur


def scene_dur(sc):
    if 'dur' in sc: return float(sc['dur'])
    if sc['type'] in ('product_hook', 'product_offer'):
        n = len(sc.get('say', '').split())
        return max(3.0 if sc['type'] == 'product_hook' else 5.0, n / 2.55 + 0.5)
    return _dur(sc)


E.scene_dur = scene_dur

if __name__ == '__main__':
    E.main()
