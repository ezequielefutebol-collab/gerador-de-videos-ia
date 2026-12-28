"""Versão realista: canoa fotográfica (gerada por IA) + letras em vetor + círculo pintado a cerdas."""
import base64, io, random
from PIL import Image
from final import *

im = Image.open(AQUI/'canoa-real.png').convert('RGBA')
print(im.size, im.getchannel('A').getextrema())
im = im.rotate(-1.8, Image.BICUBIC)
m = np.asarray(im.getchannel('A')) > 40              # ignora restos soltos de transparência
ys, xs = np.where(m.sum(1) > 3)[0], np.where(m.sum(0) > 3)[0]
im = im.crop((int(xs[0]), int(ys[0]), int(xs[-1])+1, int(ys[-1])+1)); print(im.size)
# frutos: leve subida só nas sombras, puxando para o roxo, p/ ler sobre o fundo escuro
a = np.asarray(im).astype(float); rgb = a[..., :3]/255
lum = rgb.mean(-1, keepdims=True); sombra = np.clip(1-lum/.42, 0, 1)
rgb = rgb*1.06+sombra*np.array([.085, .03, .105]); a[..., :3] = np.clip(rgb, 0, 1)*255
im = Image.fromarray(a.astype('uint8')); b = io.BytesIO(); im.save(b, 'PNG'); foto = base64.b64encode(b.getvalue()).decode()

random.seed(11)
def cerdas(a0, a1, r0, r1, larg, n):
    s = ''
    for k in range(n):
        u = (k+.5)/n-.5; borda = 1-abs(u)*1.2
        ini = a0+abs(random.gauss(0, 7))+(1-borda)*10; fim = a1-abs(random.gauss(0, 26))*(1.2-borda*.5)
        w = larg/n*random.uniform(.62, 1.55)
        t = np.linspace(0, 1, 170); ang = np.radians(ini+(fim-ini)*t)
        tt = (np.degrees(ang)-a0)/(a1-a0)
        r = r0+(r1-r0)*tt+u*larg*(.72+.28*np.sin(np.pi*tt))+np.interp(t, np.linspace(0, 1, 7), [random.gauss(0, .35) for _ in range(7)])
        ww = w*np.minimum(1, np.minimum(t/.03, (1-t)/.16))/2+.05
        c_, s_ = np.cos(ang), np.sin(ang)
        e = np.vstack([np.c_[500+(r+ww)*c_, 500+(r+ww)*s_], np.c_[500+(r-ww)*c_, 500+(r-ww)*s_][::-1]])
        s += 'M'+'L'.join(f'{x:.1f} {y:.1f}' for x, y in e)+'Z'
    return f'<path fill="#FFFDF8" fill-rule="nonzero" d="{s}"/>'
circulo = cerdas(-172, 62, 441, 456, 27, 30)+cerdas(8, 226, 441, 456, 27, 30)

L = 876; H = L*im.height/im.width; X, Y = 500-L/2, 450-H
svg = f'''<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink" viewBox="0 0 1000 1000" width="4096" height="4096">
<title>Canoas AÇAÍ</title><defs>
<radialGradient id="f" cx=".5" cy=".3" r=".75"><stop offset="0" stop-color="#5E1552"/><stop offset=".55" stop-color="#3D0733"/><stop offset="1" stop-color="#2A0424"/></radialGradient>
<filter id="s" x="-20%" y="-20%" width="140%" height="150%"><feGaussianBlur stdDeviation="9"/></filter>
<filter id="t" x="-10%" y="-10%" width="120%" height="130%"><feGaussianBlur stdDeviation="4"/></filter></defs>
<rect width="1000" height="1000" fill="url(#f)"/>{circulo}
<path d="M{X+60:.1f} {Y+H*.62:.1f}Q500 {Y+H*1.22:.1f} {X+L-60:.1f} {Y+H*.55:.1f}Z" fill="#14010F" opacity=".6" filter="url(#s)"/>
<image x="{X:.1f}" y="{Y:.1f}" width="{L}" height="{H:.1f}" xlink:href="data:image/png;base64,{foto}"/>
<g fill-rule="evenodd"><path d="{d(U(nome, acai), .12)}" fill="#14010F" opacity=".55" transform="translate(0 5)" filter="url(#t)"/>
<path d="{d(U(nome, acai), .12)}" fill="#F4BE1E"/></g></svg>'''
(AQUI.parent/'final'/'canoas-acai-realista.svg').write_text(svg)
