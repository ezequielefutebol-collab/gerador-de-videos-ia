"""Gera as pranchas da apresentação (canvas Design). Uso: python3 apresentacao.py <pasta project/>"""
import sys, json, datetime, pathlib
from marca import *
out = pathlib.Path(sys.argv[1]); out.mkdir(parents=True, exist_ok=True)
FONTE = "'Familjen Grotesk', 'Helvetica Neue', sans-serif"
KRAFT, CLARO = '#D9B98C', '#EFDDBB'

def pagina(titulo, w, h, corpo):
    return f'''<!doctype html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<title>{titulo}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Familjen+Grotesk:wght@400;600;700&display=swap">
<style>body{{margin:0}}</style>
</helmet>
<div style="width: {w}px; height: {h}px; box-sizing: border-box; position: relative; overflow: hidden; font-family: {FONTE}; background: {CREME}; color: {NOITE}">
{corpo}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":{w},"height":{h}}}}}'>
class Component extends DCLogic {{
renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''
def bloco(x, y, w, h, bg, dentro, rot=''):
    r = ''
    if rot:
        t, cor = rot
        r = f'<p style="margin: 0; position: absolute; left: 28px; top: 22px; font-size: 20px; line-height: 1.3; font-weight: 600; color: {cor}">{t}</p>'
    return (f'<div style="position: absolute; left: {x}px; top: {y}px; width: {w}px; height: {h}px; background: {bg}">'
            f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" aria-label="Canoas Açaí" style="display: block">{dentro}</svg>{r}</div>')

INFO = {
 'casco': ('Casco', 'O nome é a canoa. As letras vergam como um casco carregado de açaí.'),
 'caroco': ('Caroço', 'Letras redondas como a fruta, cortadas por canoas vistas de cima. O ç vira símbolo.'),
 'goiva': ('Goiva', 'Letra talhada em bloco e um açaizeiro de xilogravura, com cara de feira e cordel.')}
P_ = {k: (m(), s()) for k, (m, s) in PECAS.items()}

# ---------- capa
c = ''
for i, (k, bg, r, v, f, tx) in enumerate([('casco', CREME, ROXO, VERDE, None, NOITE), ('caroco', ROXO, CREME, FOLHA, None, CREME), ('goiva', FOLHA, NOITE, NOITE, None, NOITE)]):
    n, t = INFO[k]
    c += bloco(i*640, 0, 640, 900, bg, caminhos(P_[k][0], r, v, f, 65, 190, 510, 400))
    c += f'<div style="position: absolute; left: {i*640+64}px; top: 700px; width: 500px; color: {tx}"><h2 style="margin: 0 0 10px; font-size: 40px; line-height: 1.05; font-weight: 700">{i+1}. {n}</h2><p style="margin: 0; font-size: 22px; line-height: 1.4">{t}</p></div>'
(out/'Main.dc.html').write_text(pagina('Três propostas para Canoas Açaí', 1920, 900, c))

# ---------- versões
for k, (m, s) in P_.items():
    n, t = INFO[k]
    c = bloco(0, 0, 1600, 760, CREME, caminhos(m, ROXO, VERDE, ROXO, 320, 120, 960, 520), ('Principal, fundo claro', NOITE))
    c += bloco(0, 760, 800, 480, NOITE, caminhos(m, CREME, FOLHA, None, 130, 90, 540, 310), ('Fundo escuro', CREME))
    c += bloco(800, 760, 400, 480, '#FFFFFF', caminhos(m, '#111111', '#111111', None, 55, 110, 290, 270), ('Monocromática', '#111111'))
    c += bloco(1200, 760, 400, 480, '#111111', caminhos(m, '#FFFFFF', '#FFFFFF', None, 55, 110, 290, 270), ('Negativa', '#FFFFFF'))
    c += bloco(0, 1240, 480, 480, CLARO, caminhos(s, ROXO, VERDE, ROXO, 100, 100, 280, 290), ('Símbolo', NOITE))
    c += bloco(480, 1240, 480, 480, ROXO, caminhos(s, CREME, FOLHA, None, 100, 100, 280, 290))
    c += bloco(960, 1240, 320, 480, FOLHA, caminhos(s, NOITE, NOITE, None, 60, 120, 200, 240), ('Uma cor', NOITE))
    mini = ''.join(caminhos(s, ROXO, VERDE, ROXO, x-q/2, y-q/2, q, q) for x, y, q in ((160, 170, 110), (160, 290, 56), (160, 360, 32), (160, 405, 20)))
    c += bloco(1280, 1240, 320, 480, CREME, mini, ('Redução', NOITE))
    amostras = [(ROXO, 'Roxo polpa', CREME), (FOLHA, 'Verde broto', NOITE), (CREME, 'Creme tapioca', NOITE), (VERDE, 'Verde mata', '#FFFFFF'), (NOITE, 'Roxo noite', CREME)]
    for i, (h_, nome, tx) in enumerate(amostras):
        c += f'<div style="position: absolute; left: {i*320}px; top: 1720px; width: 320px; height: 150px; box-sizing: border-box; padding: 28px; background: {h_}; color: {tx}; font-size: 20px; line-height: 1.4"><strong>{nome}</strong><br>{h_}</div>'
    (out/f'{n.replace("ç","c")}.dc.html').write_text(pagina(f'{n}: versões da marca', 1600, 1870, c))

# ---------- aplicações
def fachada(m, s, parede, placa, cr, cv, cf, t1, t2, w=1060, h=600):
    g = f'<rect width="{w}" height="{h}" fill="{parede}"/><rect y="{h-46}" width="{w}" height="46" fill="#CDBB9C"/><rect y="{h-46}" width="{w}" height="6" fill="#A8946F"/>'
    g += f'<rect x="90" y="40" width="880" height="{h-86}" fill="{placa}"/>'
    g += caminhos(m, cr, cv, cf, 250, 66, 560, 186)
    n = 16; lw = 900/n                         # toldo
    for i in range(n):
        x = 80+i*lw
        g += f'<path fill="{t1 if i%2 else t2}" d="M{x+0:.1f} 284H{x+lw:.1f}V346A{lw/2:.2f} 20 0 0 1 {x:.1f} 346Z"/>'
    g += f'<rect x="80" y="276" width="900" height="12" fill="{NOITE}"/>'
    vid, luz = '#3B2A35', '#F3D9A0'
    g += f'<rect x="130" y="384" width="500" height="126" fill="{luz}"/>'
    for i, x in enumerate(range(160, 620, 66)):
        g += f'<path fill="{[ROXO, VERDE, CREME][i%3]}" d="M{x} 440h34l-5 48h-24z"/>'
    g += f'<rect x="130" y="488" width="500" height="8" fill="{NOITE}"/><path fill="none" stroke="{NOITE}" stroke-width="8" d="M130 384h500v126H130zM380 384v104"/>'
    g += f'<rect x="112" y="510" width="536" height="18" fill="{CREME}"/>'
    g += f'<rect x="700" y="384" width="190" height="{h-46-384}" fill="{luz}"/><path fill="none" stroke="{NOITE}" stroke-width="8" d="M700 {h-46}V384h190v{h-46-384}M795 384v{h-46-384}"/><rect x="780" y="460" width="6" height="42" fill="{NOITE}"/><rect x="804" y="460" width="6" height="42" fill="{NOITE}"/>'
    return g

def copo(m, corpo, cr, cv, cf, faixa, borda):
    g = f'<ellipse cx="270" cy="545" rx="150" ry="12" fill="#000" opacity=".16"/>'
    g += f'<path fill="{VERDE}" d="M368 34l18 8-62 150-18-8z"/>'
    g += '<path fill="#2B0B2D" d="M112 196c-6-34 22-52 50-50 10-34 58-46 84-22 28-22 74-12 82 20 40-8 78 14 82 52z"/>'
    g += '<path fill="#4F1650" d="M170 160c14-20 44-24 60-8-22-4-42 2-60 8zM286 146c16-10 36-6 44 8-14-6-30-8-44-8z"/>'
    for x, y, a in ((210, 172, -14), (268, 160, 10), (326, 178, 22)):
        g += f'<g transform="translate({x} {y}) rotate({a})"><ellipse rx="29" ry="18" fill="#F4DC9A"/><ellipse rx="21" ry="12" fill="#FBEDC4"/><path stroke="#B08A45" stroke-width="3" stroke-linecap="round" d="M-6 0h1M5 -3h1M4 5h1"/></g>'
    g += f'<path fill="{corpo}" d="M100 204H440L402 532Q400 545 386 545H154Q140 545 138 532Z"/><path fill="{faixa}" d="M136.500 516H403.500L402 532Q400 545 386 545H154Q140 545 138 532Z"/><rect x="88" y="190" width="364" height="26" rx="13" fill="{borda}"/>'
    return g+caminhos(m, cr, cv, cf, 148, 250, 244, 230)

def camiseta(s, cor, cr, cv, cf):
    g = f'<path fill="{cor}" d="M150 78l58-26c14 26 110 26 124 0l58 26 96 92-62 62-42-32v246H158V200l-42 32-62-62z"/>'
    g += f'<path fill="none" stroke="#000" stroke-opacity=".22" stroke-width="5" d="M198 57c16 38 128 38 144 0M158 200l6-44M382 200l-6-44"/>'
    return g+caminhos(s, cr, cv, cf, 195, 150, 150, 170)

def sacola(m, s, cor, cr, cv, cf):
    g = '<ellipse cx="200" cy="462" rx="150" ry="10" fill="#000" opacity=".15"/>'
    g += '<path fill="none" stroke="#7A5A34" stroke-width="9" d="M140 116c0-84 120-84 120 0"/>'
    g += f'<path fill="{cor}" d="M66 108H334V460H66z"/><path fill="#000" opacity=".12" d="M300 108h34v352h-34z"/>'
    return g+caminhos(m, cr, cv, cf, 88, 170, 192, 210)

def cardapio(m, bg, ink, cr, cv, cf):
    g = f'<g transform="rotate(-4 200 240)"><rect x="66" y="40" width="268" height="406" fill="#000" opacity=".16"/><rect x="58" y="32" width="268" height="406" fill="{bg}"/>'
    g += caminhos(m, cr, cv, cf, 88, 54, 208, 112)
    for i, (a, b) in enumerate((('Copo 300 ml', 'R$ 00'), ('Copo 500 ml', 'R$ 00'), ('Tigela 700 ml', 'R$ 00'), ('Barca', 'R$ 00'))):
        y = 218+i*46
        g += f'<text x="84" y="{y}" font-family="{FONTE}" font-weight="700" font-size="20" fill="{ink}">{a}</text><text x="300" y="{y}" text-anchor="end" font-family="{FONTE}" font-weight="600" font-size="18" fill="{ink}">{b}</text><rect x="84" y="{y+13}" width="216" height="2" fill="{ink}" opacity=".3"/>'
    return g+f'<text x="84" y="412" font-family="{FONTE}" font-size="16" fill="{ink}">Preços de exemplo</text></g>'

def redes(s, k, a, b, ca, cb):
    g = f'<circle cx="150" cy="165" r="112" fill="#FFFFFF"/><circle cx="150" cy="165" r="102" fill="{a}"/>'+caminhos(s, *ca, 88, 95, 124, 134)
    g += f'<g transform="rotate(8 275 345)"><circle cx="275" cy="345" r="100" fill="#000" opacity=".15" transform="translate(5 6)"/><circle cx="275" cy="345" r="100" fill="#FFFFFF"/><circle cx="275" cy="345" r="90" fill="{b}"/>'+caminhos(s, *cb, 221, 286, 108, 116)+'</g>'
    return g

K = (CREME, FOLHA, None); L_ = (ROXO, VERDE, ROXO); N_ = (NOITE, NOITE, None)
CENA = {
 'casco': dict(par='#E3C79A', placa=ROXO, f=K, t=(CREME, VERDE), copo=(CREME, *L_, VERDE, VERDE), bc=FOLHA, cam=(ROXO, *K), bcam=CLARO, sac=(KRAFT, *N_), bsac=FOLHA, car=(CREME, NOITE, *L_), bcar=ROXO, red=(ROXO, CREME, K, L_), bred=VERDE),
 'caroco': dict(par=CLARO, placa=FOLHA, f=(ROXO, CREME, None), t=(ROXO, CREME), copo=(ROXO, *K, FOLHA, FOLHA), bc=CREME, cam=(CREME, *L_), bcam=ROXO, sac=(CREME, *L_), bsac=FOLHA, car=(ROXO, CREME, *K), bcar=CLARO, red=(FOLHA, ROXO, (NOITE, CREME, None), K), bred=VERDE),
 'goiva': dict(par=VERDE, placa=CREME, f=L_, t=(ROXO, FOLHA), copo=(FOLHA, *N_, NOITE, CREME), bc=ROXO, cam=(NOITE, *K), bcam=FOLHA, sac=(KRAFT, *N_), bsac=CREME, car=(CREME, NOITE, *L_), bcar=VERDE, red=(NOITE, CREME, K, L_), bred=KRAFT)}
esc = lambda b: NOITE if b in (FOLHA, CREME, CLARO, KRAFT, '#E3C79A') else CREME
for k, (m, s) in P_.items():
    n, _ = INFO[k]; q = CENA[k]
    rot = lambda t, b: (t, esc(b))
    c = bloco(0, 0, 1060, 600, q['par'], fachada(m, s, q['par'], q['placa'], *q['f'], *q['t']))
    c += bloco(1060, 0, 540, 600, q['bc'], copo(m, *q['copo']))
    c += bloco(0, 600, 400, 500, q['bsac'], sacola(m, s, *q['sac']))
    c += bloco(400, 600, 400, 500, q['bcar'], cardapio(m, *q['car']))
    c += bloco(800, 600, 400, 500, q['bcam'], '<g transform="translate(-16 20) scale(.8)">'+camiseta(s, *q['cam'])+'</g>')
    c += bloco(1200, 600, 400, 500, q['bred'], redes(s, k, *q['red']))
    (out/f'{n.replace("ç","c")}-aplicacoes.dc.html').write_text(pagina(f'{n}: aplicações', 1600, 1100, c))

B = {'Main.dc.html': dict(x=0, y=0, w=1920, h=900, title='Três propostas')}
for i, k in enumerate(P_):
    n = INFO[k][0]; a = n.replace('ç', 'c')
    B[f'{a}.dc.html'] = dict(x=i*1680, y=1300, w=1600, h=1870, title=f'{i+1}. {n}: versões')
    B[f'{a}-aplicacoes.dc.html'] = dict(x=i*1680, y=3290, w=1600, h=1100, title=f'{i+1}. {n}: aplicações')
json.dump({'v': 3, 'createdOnFiles': {'v': 1, 'at': datetime.datetime.now(datetime.UTC).strftime('%Y-%m-%dT%H:%M:%SZ')},
  'title': 'Canoas Açaí: propostas de marca', 'launch': {'view': 'canvas'}, 'pages': [], 'boards': B, 'order': list(B), 'notes': {}, 'designSystems': []},
  open(out/'canvas.json', 'w'), ensure_ascii=False)
