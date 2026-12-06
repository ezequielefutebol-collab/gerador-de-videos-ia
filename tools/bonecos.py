"""Biblioteca do formato "bonecos no palco escuro" (skill video-bonecos).

Cada vídeo tem um build.py curto que importa isto, define o roteiro (legendas), as cenas e os efeitos,
e chama `Video.write()`. Os HTML gerados são estáticos e editáveis no Studio do HyperFrames.

    import sys, os; sys.path.insert(0, os.path.join(os.path.dirname(__file__), "../../tools"))
    from bonecos import *
"""
import json, os, random

W, H, F = 1080, 1920, 1330          # canvas e linha do chão
GOLD, RED, INK, GREY, DIM = "#F2B53C", "#E5484D", "#F4F4F2", "#7C7C80", "#4A4A4F"
# Zona segura 9:16 (TikTok/Reels/Shorts): texto entre y 288-1248; x 120-888 acima de y 840, 120-780 abaixo.

POSES = {
    "stand":   dict(lt=3, ls=-2, rt=-3, rs=2, la=7, lf=-3, ra=-7, rf=3),
    "akimbo":  dict(lt=6, ls=-3, rt=-6, rs=3, la=42, lf=-100, ra=-42, rf=100),
    "victory": dict(lt=7, ls=-3, rt=-7, rs=3, la=150, lf=14, ra=-150, rf=-14),
    "point":   dict(lt=3, ls=-2, rt=-3, rs=2, la=7, lf=-3, ra=-96, rf=-6),
    "reach":   dict(lt=3, ls=-2, rt=-3, rs=2, la=7, lf=-3, ra=-58, rf=-24),
    "reach2":  dict(lt=3, ls=-2, rt=-3, rs=2, la=7, lf=-3, ra=-82, rf=-8),
    "carry":   dict(lt=3, ls=-2, rt=-3, rs=2, la=14, lf=-6, ra=-16, rf=8),
    "phone":   dict(lt=3, ls=-2, rt=-3, rs=2, la=18, lf=-140, ra=-18, rf=140),
    "type":    dict(lt=3, ls=-2, rt=-3, rs=2, la=30, lf=-95, ra=-30, rf=95),
    "crossed": dict(lt=3, ls=-2, rt=-3, rs=2, la=-10, lf=-125, ra=10, rf=125),
    "run1":    dict(lt=34, ls=6, rt=-30, rs=34, la=-38, lf=-30, ra=40, rf=30),
    "run2":    dict(lt=-30, ls=34, rt=34, rs=6, la=40, lf=30, ra=-38, rf=-30),
    "crouch":  dict(lt=24, ls=-44, rt=-24, rs=44, la=24, lf=-10, ra=-24, rf=10),
    "fallen":  dict(lt=10, ls=-6, rt=-14, rs=8, la=-150, lf=10, ra=150, rf=-10),
}

def fig(fid, x, s, kind="hero", floor=F, extra_rf=""):
    """Boneco (vista frontal) com o quadril em (x, floor-182*s). A escala vem do GSAP: tl.set(id, {scale}) no tempo 0."""
    def limb(cls, key, left, top, child_key, child_top, extra=""):
        return (f'<div class="limb {cls}" id="{fid}-{key}" style="left:{left}px;top:{top}px">'
                f'<div class="limb {cls}2" id="{fid}-{child_key}" style="left:0;top:{child_top}px">{extra}</div></div>')
    top = floor - 182 * s
    return (f'<div class="fig {kind}" id="{fid}" data-layout-ignore style="left:{x}px;top:{top:.1f}px">'
            + limb("thigh back", "lt", -24, -14, "ls", 74) + limb("arm back", "la", -40, -131, "lf", 60)
            + '<div class="torso"></div><div class="head"></div>'
            + limb("thigh", "rt", -4, -14, "rs", 74) + limb("arm", "ra", 14, -131, "rf", 60, extra_rf) + "</div>")

def pill(pid, text, kind, x, y, tail=False):
    """Etiqueta centrada em x, topo em y. kind: gold | line | neg."""
    cls = f"pill {kind}" + (" tail" if tail else "")
    return f'<div class="pill-anchor" style="left:{x}px;top:{y}px"><div class="{cls}" id="{pid}">{text}</div></div>'

def pool(x, y=F, w=420, pid=None, opacity=None):
    i = f' id="{pid}"' if pid else ""
    o = f"opacity:{opacity};" if opacity is not None else ""
    return f'<div class="pool"{i} style="left:{x}px;top:{y}px;width:{w}px;margin-left:{-w // 2}px;{o}"></div>'

def qmark(qid, x, y, size=260):
    """Interrogação dourada grande atrás do herói, para o gancho-pergunta (centrada em x, topo em y)."""
    return (f'<div class="qmark" id="{qid}" style="left:{x - size // 2}px;top:{y}px;width:{size}px;font-size:{size}px">?</div>')


def comment(cid, text, x, y, w=640):
    """Balão de comentário (pergunta final para gerar comentários). Centrado em x, topo em y. Texto ≤ 2 linhas."""
    return (f'<div class="comment" id="{cid}" style="left:{x - w // 2}px;top:{y}px;width:{w}px">'
            f'<div class="cico"><i></i><i></i><i></i></div><div class="ctext">{text}</div></div>')


def clock(cid, x, y, d=140):
    return (f'<div class="clock" style="left:{x - d // 2}px;top:{y - d // 2}px;width:{d}px;height:{d}px">'
            f'<div class="hand hh" id="{cid}-hh" style="height:{d * 0.27:.0f}px"></div>'
            f'<div class="hand mh" id="{cid}-mh" style="height:{d * 0.39:.0f}px"></div></div>')

COMMON_CSS = f"""
    #root {{ position:absolute; inset:0; overflow:hidden; }}
    .stage {{ position:absolute; left:0; top:0; width:{W}px; height:{F}px;
      -webkit-box-reflect: below 0px linear-gradient(to bottom, rgba(0,0,0,0) 66%, rgba(255,255,255,0.30) 100%); }}
    .pool {{ position:absolute; height:90px; margin-top:-45px;
      background: radial-gradient(ellipse at 50% 50%, rgba(242,181,60,0.34) 0%, rgba(242,181,60,0.12) 40%, rgba(242,181,60,0) 70%); }}
    .pill-anchor {{ position:absolute; width:640px; margin-left:-320px; display:flex; justify-content:center; }}
    .pill {{ display:inline-block; position:relative; white-space:nowrap; border-radius:999px; transform-origin:50% 100%; }}
    .pill.gold {{ background:{GOLD}; color:#0B0B0C; font:400 36px/1 "Archivo Black", sans-serif; padding:16px 30px 14px; letter-spacing:0.01em;
      box-shadow: 0 0 34px rgba(242,181,60,0.28); }}
    .pill.line {{ background:rgba(10,10,11,0.85); color:{INK}; border:2px solid #E8E8E6; font:700 30px/1 "Inter", sans-serif; padding:12px 22px; letter-spacing:0.08em; }}
    .pill.neg {{ background:rgba(10,10,11,0.85); color:{RED}; border:2px solid {RED}; font:700 30px/1 "Inter", sans-serif; padding:12px 22px; letter-spacing:0.08em; }}
    .pill.tail::after {{ content:""; position:absolute; left:50%; bottom:-9px; width:18px; height:18px; margin-left:-9px;
      background:inherit; border-right:inherit; border-bottom:inherit; transform:rotate(45deg); }}
    .obj {{ position:absolute; border:4px solid #EDEDEB; border-radius:10px; }}
    .coin {{ position:absolute; width:56px; height:18px; margin-left:-28px; border-radius:50%; background:{GOLD}; border:2px solid #8E5F0A; border-top-color:#FFE19A; }}
    .qmark {{ position:absolute; text-align:center; font-family:"Archivo Black", sans-serif; line-height:1; color:{GOLD};
      opacity:0.22; text-shadow:0 0 60px rgba(242,181,60,0.35); transform-origin:50% 60%; }}
    .comment {{ position:absolute; display:flex; align-items:center; gap:22px; padding:24px 30px; border-radius:30px;
      background:{INK}; box-shadow:0 0 40px rgba(255,255,255,0.18); transform-origin:15% 100%; }}
    .comment::after {{ content:""; position:absolute; left:48px; bottom:-20px; border:12px solid transparent;
      border-top:14px solid {INK}; border-left:14px solid {INK}; }}
    .comment .cico {{ flex:0 0 auto; width:64px; height:48px; border-radius:16px; background:{GOLD}; display:flex;
      align-items:center; justify-content:center; gap:7px; }}
    .comment .cico i {{ width:9px; height:9px; border-radius:50%; background:#0B0B0C; }}
    .comment .ctext {{ font:400 38px/1.12 "Archivo Black", sans-serif; color:#0B0B0C; text-transform:uppercase; }}
    .clock {{ position:absolute; border-radius:50%; border:5px solid #EDEDEB; }}
    .hand {{ position:absolute; left:50%; bottom:50%; border-radius:6px; background:#EDEDEB; transform-origin:50% 100%; }}
    .hand.hh {{ width:9px; margin-left:-4.5px; }}
    .hand.mh {{ width:6px; margin-left:-3px; }}
    .fig {{ position:absolute; width:0; height:0; transform-origin:0 0; --c:{INK}; --b:#D8D8D4; }}
    .fig.other {{ --c:{GREY}; --b:#5E5E62; }}
    .fig.far {{ --c:#5C5C60; --b:#47474B; }}
    .fig.hero {{ filter: drop-shadow(0 0 14px rgba(255,255,255,0.32)); }}
    .fig .limb {{ position:absolute; border-radius:999px; background:var(--c); }}
    .fig .back, .fig .back .limb {{ background:var(--b); }}
    .fig .thigh {{ width:28px; height:104px; transform-origin:50% 14px; }}
    .fig .thigh2 {{ width:28px; height:122px; transform-origin:50% 14px; }}
    .fig .arm {{ width:26px; height:86px; transform-origin:50% 13px; }}
    .fig .arm2 {{ width:26px; height:84px; transform-origin:50% 13px; }}
    .fig .torso {{ position:absolute; left:-23px; top:-136px; width:46px; height:150px; border-radius:23px; background:var(--c); }}
    .fig .head {{ position:absolute; left:-32px; top:-214px; width:64px; height:64px; border-radius:50%; background:var(--c); }}
"""

JS_HELPERS = """
      const POSES = %s;
      function pose(id, name, t, d, ease) {
        const p = POSES[name];
        for (const k in p) {
          if (!d) tl.set("#" + id + "-" + k, { rotation: p[k] }, t);
          else tl.to("#" + id + "-" + k, { rotation: p[k], duration: d, ease: ease || "power3.out" }, t);
        }
      }
      function pop(sel, t) {
        tl.fromTo(sel, { scale: 0.6, opacity: 0 }, { scale: 1, opacity: 1, duration: 0.35, ease: "back.out(1.6)" }, t);
      }
      function enter(sel) {
        tl.fromTo(sel, { opacity: 0, filter: "blur(6px)" }, { opacity: 1, filter: "blur(0px)", duration: 0.15, ease: "power2.out" }, 0);
      }
""" % json.dumps(POSES)


class Video:
    def __init__(self, root, off=0.2, tail=2.3):
        self.root = root
        words = json.load(open(os.path.join(root, "transcript.json")))["words"]
        self.words = [w for w in words if w.get("type", "word") == "word"]
        self.off = off
        self.narr_end = self.words[-1]["end"] + off
        self.end = round(self.narr_end + tail, 2)
        self.scenes, self.order, self.start, self.dur, self.sfx = {}, [], {}, {}, []

    def wt(self, i):
        return round(self.words[i]["start"] + self.off, 3)

    def cut_before(self, i):
        return round(self.wt(i) - 0.08, 3)

    def plan(self, names, first_words):
        """names: cenas em ordem; first_words: índice da 1ª palavra de cada cena a partir da 2ª."""
        cuts = [0] + [self.cut_before(i) for i in first_words] + [self.end]
        for k, n in enumerate(names):
            self.order.append(n)
            self.start[n] = cuts[k]
            self.dur[n] = round(cuts[k + 1] - cuts[k], 3)

    def L(self, sid, t):
        return round(t - self.start[sid], 3)

    def scene(self, sid, css, body, js):
        self.scenes[sid] = f"""<template>
  <style>{COMMON_CSS}{css}
  </style>
  <div id="root" data-composition-id="{sid}" data-width="{W}" data-height="{H}">
{body}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});{JS_HELPERS}
{js}
      window.__timelines["{sid}"] = tl;
    }})();
  </script>
</template>
"""

    def add_sfx(self, sid, f, picture_t, peak, vol, dur):
        """Coloca o efeito para o pico cair 1 frame depois da imagem."""
        self.sfx.append((sid, f, round(picture_t + 0.033 - peak, 3), vol, dur))

    def captions_html(self, groups, prelit=(0,)):
        """prelit: grupos já acesos no frame 0 (o gancho vira a capa do vídeo); a palavra só ganha força ao ser falada."""
        groups_html, js = [], []
        for gi, (l1, l2, style, keys) in enumerate(groups):
            sid = self.order[gi]
            s0, d = self.start[sid], self.dur[sid]
            lit = gi in prelit
            def words_html(rng, cls):
                if not rng:
                    return ""
                spans = []
                for i in range(rng[0], rng[1] + 1):
                    c = keys.get(i, INK)
                    if lit:
                        spans.append(f'<span class="w" id="w{i}" style="color:{c};opacity:0.72">{self.words[i]["text"]}</span>')
                        js.append(f'tl.to("#w{i}", {{ opacity: 1, duration: 0.1, ease: "none" }}, {self.wt(i)});')
                        continue
                    spans.append(f'<span class="w" id="w{i}">{self.words[i]["text"]}</span>')
                    js.append(f'tl.to("#w{i}", {{ color: "{c}", duration: 0.1, ease: "none" }}, {self.wt(i)});')
                    js.append(f'tl.fromTo("#w{i}", {{ filter: "blur(4px)" }}, {{ filter: "blur(0px)", duration: 0.12, ease: "power2.out", immediateRender: false }}, {self.wt(i)});')
                return f'<div class="{cls}">{" ".join(spans)}</div>'
            groups_html.append(f'    <div class="cap clip" id="cap{gi}" data-start="{s0}" data-duration="{d}" data-track-index="0">'
                               f'{words_html(l1, "l1")}{words_html(l2, "l2 " + style)}</div>')
        return f"""<template>
  <style>
    #root {{ position:absolute; inset:0; }}
    .cap {{ position:absolute; left:120px; top:300px; width:768px; text-align:center; }}
    .w {{ color:{DIM}; display:inline-block; }}
    .l1 {{ font:700 40px/1.25 "Inter", sans-serif; letter-spacing:-0.01em; }}
    .l2.big {{ margin-top:10px; font:400 68px/1.06 "Archivo Black", sans-serif; text-transform:uppercase; letter-spacing:-0.01em; }}
    .l2.serif {{ margin-top:6px; font:italic 400 84px/1.1 "Playfair Display", serif; }}
    .l2 .w {{ text-shadow: 0 0 22px rgba(255,255,255,0.10); }}
  </style>
  <div id="root" data-composition-id="legendas" data-width="{W}" data-height="{H}" data-layout-allow-overlap>
{chr(10).join(groups_html)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      ' + l for l in js)}
      window.__timelines["legendas"] = tl;
    }})();
  </script>
</template>
"""

    @staticmethod
    def skyline(seed, hmin, hmax, fill, win, base=1180):
        rnd = random.Random(seed)
        x, rects = -40, []
        while x < W + 40:
            w = rnd.randint(70, 150); h = rnd.randint(hmin, hmax)
            rects.append(f'<rect x="{x}" y="{base - h}" width="{w}" height="{h}" fill="{fill}"/>')
            for wy in range(base - h + 18, base - 20, 26):
                for wx in range(x + 12, x + w - 16, 22):
                    if rnd.random() < 0.72:
                        rects.append(f'<rect x="{wx}" y="{wy}" width="10" height="14" fill="{win}"/>')
            x += w + rnd.randint(4, 26)
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{W + 160}" height="{base}" viewBox="-80 0 {W + 160} {base}">{"".join(rects)}</svg>'

    def write(self, captions, music_dur, narr_dur, narr_vol=0.75, music_vol=0.18, sky_seed=(3, 9), prelit=(0,), fade=True):
        R = self.root
        os.makedirs(os.path.join(R, "compositions"), exist_ok=True)
        open(os.path.join(R, "assets/skyline-longe.svg"), "w").write(self.skyline(sky_seed[0], 380, 760, "#1C1C1F", "#26262A"))
        open(os.path.join(R, "assets/skyline-perto.svg"), "w").write(self.skyline(sky_seed[1], 200, 520, "#202024", "#2C2C31"))
        for s, html in self.scenes.items():
            open(os.path.join(R, "compositions", f"{s}.html"), "w").write(html)
        open(os.path.join(R, "compositions", "legendas.html"), "w").write(self.captions_html(captions, prelit))
        lanes_end, sfx_html = {}, []
        for sid, f, t0, vol, d in sorted(self.sfx, key=lambda s: s[2]):
            lane = 5
            while lanes_end.get(lane, -1) > t0:
                lane += 1
            lanes_end[lane] = t0 + d
            sfx_html.append(f'      <audio id="{sid}" class="clip" src="assets/audio/{f}.mp3" data-start="{t0:.3f}" '
                            f'data-duration="{d}" data-track-index="{lane}" data-volume="{vol}"></audio>')
        hosts = [f'''      <div id="{s}" data-composition-id="{s}" data-composition-src="compositions/{s}.html" data-start="{self.start[s]}"
        data-duration="{self.dur[s]}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{i + 2}"></div>'''
                 for i, s in enumerate(self.order)]
        END = self.end
        # narr_dur=None: vídeo sem narração (formato "frase"; o tempo das palavras vem de um transcript.json escrito à mão).
        narr_html = ("" if narr_dur is None else
                     f'      <audio id="narracao" class="clip" src="assets/audio/narracao.mp3" data-start="{self.off}" '
                     f'data-duration="{narr_dur}" data-track-index="3" data-volume="{narr_vol}"></audio>\n')
        fade_js = (f'      tl.fromTo("#fade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, ease: "power2.in" }}, {round(END - 0.5, 2)});\n' if fade else "")
        index = f"""<!doctype html>
<html lang="pt-BR">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width={W}, height={H}" />
    <script src="assets/vendor/gsap.min.js"></script>
    <style>
      * {{ margin:0; padding:0; box-sizing:border-box; }}
      html, body {{ width:{W}px; height:{H}px; overflow:hidden; background:#0A0A0B; }}
      #root {{ position:relative; width:{W}px; height:{H}px; overflow:hidden; background:#0A0A0B; }}
      #bg {{ position:absolute; inset:0; background:#0A0A0B; }}
      .sky {{ position:absolute; left:-80px; top:0; width:{W + 160}px; height:1180px; }}
      #sky-far {{ opacity:0.75; filter: blur(1.5px); }}
      #sky-near {{ opacity:0.9; }}
      #horizon {{ position:absolute; left:0; top:900px; width:{W}px; height:330px;
        background: linear-gradient(180deg, rgba(10,10,11,0) 0%, rgba(10,10,11,0.75) 75%, #0A0A0B 100%); }}
      #floor {{ position:absolute; left:0; top:1180px; width:{W}px; height:{H - 1180}px;
        background: linear-gradient(180deg, rgba(255,255,255,0.035) 0%, rgba(255,255,255,0.012) 30%, rgba(0,0,0,0) 70%); }}
      #spot {{ position:absolute; left:0; top:0; width:{W}px; height:1500px;
        background: radial-gradient(ellipse 36% 88% at 50% 0%, rgba(255,255,255,0.09) 0%, rgba(255,255,255,0.035) 50%, rgba(255,255,255,0) 78%); }}
      #fade {{ position:absolute; inset:0; background:#000; opacity:0; z-index:50; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{END}" data-width="{W}" data-height="{H}" data-fps="30">
      <div id="bg"></div>
      <img id="sky-far" class="sky" src="assets/skyline-longe.svg" alt="" />
      <img id="sky-near" class="sky" src="assets/skyline-perto.svg" alt="" />
      <div id="horizon"></div>
      <div id="floor"></div>
      <div id="spot"></div>
{chr(10).join(hosts)}
      <div id="legendas" data-composition-id="legendas" data-composition-src="compositions/legendas.html" data-start="0"
        data-duration="{END}" data-track-index="2" data-track-kind="captions" data-width="{W}" data-height="{H}" style="z-index:40"></div>
      <div id="fade"></div>

{narr_html}      <audio id="trilha" class="clip" src="assets/audio/trilha.mp3" data-start="0" data-duration="{min(music_dur, END)}" data-track-index="4" data-volume="{music_vol}" data-fade-out="1.2"></audio>
{chr(10).join(sfx_html)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#sky-far", {{ x: 0 }}, {{ x: -30, duration: {END}, ease: "none" }}, 0);
      tl.fromTo("#sky-near", {{ x: 0 }}, {{ x: -70, duration: {END}, ease: "none" }}, 0);
{fade_js}      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""
        open(os.path.join(R, "index.html"), "w").write(index)
        return {s: (self.start[s], self.dur[s]) for s in self.order}
