#!/usr/bin/env python3
"""Gera index.html e compositions/*.html a partir de transcript.json.

Formato "bonecos no palco escuro" (skill video-bonecos). Rode `python3 build.py` depois de mudar
o roteiro, a narração ou um tempo; os HTML gerados são estáticos e editáveis no Studio.
"""
import json, os, random

ROOT = os.path.dirname(os.path.abspath(__file__))
W, H, F = 1080, 1920, 1330          # canvas e linha do chão
OFF = 0.20                          # a narração começa 0,2 s depois do frame 0
END = 34.3                          # duração total do vídeo

WORDS = json.load(open(os.path.join(ROOT, "transcript.json")))["words"]
WORDS = [w for w in WORDS if w.get("type", "word") == "word"]
def wt(i):  # tempo absoluto (raiz) da palavra i
    return round(WORDS[i]["start"] + OFF, 3)

GOLD, RED, INK, GREY, DIM = "#F2B53C", "#E5484D", "#F4F4F2", "#7C7C80", "#4A4A4F"

# ---------------------------------------------------------------- cenas (fronteira = frase)
CUTS = [0, wt(9) - 0.08, wt(19) - 0.08, wt(32) - 0.08, wt(34) - 0.08, wt(51) - 0.08, wt(63) - 0.08, wt(71) - 0.08, END]
SCENES = ["palco", "quarto", "gasto", "pouco", "juros", "sorte", "pressa", "liberdade"]
START = {s: round(CUTS[i], 3) for i, s in enumerate(SCENES)}
DUR = {s: round(CUTS[i + 1] - CUTS[i], 3) for i, s in enumerate(SCENES)}

# legenda: (linha 1, linha 2, estilo da linha 2, palavras-chave)
CAPTIONS = [
    ((0, 5), (6, 8), "big", {8: GOLD}),
    ((9, 13), (14, 18), "big", {18: GOLD}),
    ((19, 27), (28, 31), "big", {22: RED, 30: GOLD, 31: GOLD}),
    (None, (32, 33), "serif", {}),
    ((34, 44), (45, 50), "big", {46: GOLD, 47: GOLD, 48: GOLD, 49: GOLD, 50: GOLD}),
    ((51, 56), (57, 62), "big", {56: RED, 62: GOLD}),
    ((63, 67), (68, 70), "big", {67: RED, 70: GOLD}),
    ((71, 72), (73, 74), "big", {73: GOLD}),
]

# ---------------------------------------------------------------- boneco (vista frontal)
POSES = {
    "stand":   dict(lt=3, ls=-2, rt=-3, rs=2, la=7, lf=-3, ra=-7, rf=3),
    "akimbo":  dict(lt=6, ls=-3, rt=-6, rs=3, la=42, lf=-100, ra=-42, rf=100),
    "victory": dict(lt=7, ls=-3, rt=-7, rs=3, la=150, lf=14, ra=-150, rf=-14),
    "point":   dict(lt=3, ls=-2, rt=-3, rs=2, la=7, lf=-3, ra=-96, rf=-6),
    "reach":   dict(lt=3, ls=-2, rt=-3, rs=2, la=7, lf=-3, ra=-58, rf=-24),
    "carry":   dict(lt=3, ls=-2, rt=-3, rs=2, la=14, lf=-6, ra=-16, rf=8),
    "run1":    dict(lt=34, ls=6, rt=-30, rs=34, la=-38, lf=-30, ra=40, rf=30),
    "run2":    dict(lt=-30, ls=34, rt=34, rs=6, la=40, lf=30, ra=-38, rf=-30),
    "crouch":  dict(lt=24, ls=-44, rt=-24, rs=44, la=24, lf=-10, ra=-24, rf=10),
    "fallen":  dict(lt=10, ls=-6, rt=-14, rs=8, la=-150, lf=10, ra=150, rf=-10),
}

def fig(fid, x, s, kind="hero", floor=F, extra_rf=""):
    """Boneco com o quadril em (x, floor-182*s); a escala vem do GSAP (tl.set no tempo 0)."""
    def limb(cls, key, left, top, child_key, child_top, extra=""):
        return (f'<div class="limb {cls}" id="{fid}-{key}" style="left:{left}px;top:{top}px">'
                f'<div class="limb {cls}2" id="{fid}-{child_key}" style="left:0;top:{child_top}px">{extra}</div></div>')
    top = floor - 182 * s
    return (
        f'<div class="fig {kind}" id="{fid}" data-layout-ignore style="left:{x}px;top:{top:.1f}px">'
        + limb("thigh back", "lt", -24, -14, "ls", 74)
        + limb("arm back", "la", -40, -131, "lf", 60)
        + '<div class="torso"></div><div class="head"></div>'
        + limb("thigh", "rt", -4, -14, "rs", 74)
        + limb("arm", "ra", 14, -131, "rf", 60, extra_rf)
        + "</div>"
    )

FIG_CSS = f"""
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

COMMON_CSS = f"""
    #root {{ position:absolute; inset:0; overflow:hidden; }}
    .stage {{ position:absolute; left:0; top:0; width:{W}px; height:{F}px;
      -webkit-box-reflect: below 0px linear-gradient(to bottom, rgba(0,0,0,0) 66%, rgba(255,255,255,0.30) 100%); }}
    .pool {{ position:absolute; width:420px; height:90px; margin-left:-210px; margin-top:-45px;
      background: radial-gradient(ellipse at 50% 50%, rgba(242,181,60,0.34) 0%, rgba(242,181,60,0.12) 40%, rgba(242,181,60,0) 70%); }}
    .pill-anchor {{ position:absolute; width:640px; margin-left:-320px; display:flex; justify-content:center; }}
    .pill {{ display:inline-block; position:relative; white-space:nowrap; border-radius:999px; transform-origin:50% 100%; }}
    .pill.gold {{ background:{GOLD}; color:#0B0B0C; font:400 36px/1 "Archivo Black", sans-serif; padding:16px 30px 14px; letter-spacing:0.01em;
      box-shadow: 0 0 34px rgba(242,181,60,0.28); }}
    .pill.line {{ background:rgba(10,10,11,0.85); color:{INK}; border:2px solid #E8E8E6; font:700 30px/1 "Inter", sans-serif; padding:12px 22px; letter-spacing:0.08em; }}
    .pill.neg {{ background:rgba(10,10,11,0.85); color:{RED}; border:2px solid {RED}; font:700 28px/1 "Inter", sans-serif; padding:12px 22px; letter-spacing:0.08em; }}
    .pill.tail::after {{ content:""; position:absolute; left:50%; bottom:-9px; width:18px; height:18px; margin-left:-9px;
      background:inherit; border-right:inherit; border-bottom:inherit; transform:rotate(45deg); }}
    .obj {{ position:absolute; border:4px solid #EDEDEB; border-radius:10px; }}
    .coin {{ position:absolute; width:56px; height:18px; margin-left:-28px; border-radius:50%;
      background:{GOLD}; border:2px solid #8E5F0A; border-top-color:#FFE19A; }}
""" + FIG_CSS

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

def pill(pid, text, kind, x, y, tail=False):
    cls = f"pill {kind}" + (" tail" if tail else "")
    return f'<div class="pill-anchor" style="left:{x}px;top:{y}px"><div class="{cls}" id="{pid}">{text}</div></div>'

def scene_file(sid, css, body, js):
    return f"""<template>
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

def L(sid, t):  # tempo local da cena
    return round(t - START[sid], 3)

scenes = {}

# ---------------------------------------------------------------- 1 palco: motivação x disciplina
sid = "palco"
body = f"""    <div class="stage" id="s1-stage">
      <div class="pool" style="left:700px;top:{F}px"></div>
      {fig("s1-m", 330, 0.9, "other")}
      {fig("s1-h", 700, 1.0, "hero")}
      {pill("s1-pm", "MOTIVAÇÃO", "line", 330, 900, True)}
      {pill("s1-pd", "DISCIPLINA", "gold", 700, 840, True)}
    </div>"""
js = f"""      tl.set("#s1-m", {{ scale: 0.9 }}, 0); tl.set("#s1-h", {{ scale: 1.0 }}, 0);
      pose("s1-m", "stand", 0, 0); pose("s1-h", "stand", 0, 0);
      tl.fromTo("#s1-stage", {{ scale: 1 }}, {{ scale: 1.035, duration: {DUR[sid]}, ease: "none", transformOrigin: "55% 80%" }}, 0);
      pop("#s1-pm", {L(sid, wt(5))});
      tl.to(["#s1-m", "#s1-pm"], {{ opacity: 0.35, duration: 0.3, ease: "power2.out" }}, {L(sid, wt(6))});
      pose("s1-h", "akimbo", {L(sid, wt(7))}, 0.35);
      pop("#s1-pd", {L(sid, wt(8))});"""
scenes[sid] = scene_file(sid, "", body, js)

# ---------------------------------------------------------------- 2 quarto: acorda quando quer / às cinco
sid = "quarto"
def bed(x):
    return (f'<div class="obj" style="left:{x}px;top:{F-118}px;width:400px;height:58px;border-radius:12px"></div>'
            f'<div class="obj" style="left:{x}px;top:{F-190}px;width:0;height:190px;border-width:0 0 0 5px;border-radius:0"></div>'
            f'<div class="obj" style="left:{x+395}px;top:{F-150}px;width:0;height:150px;border-width:0 0 0 5px;border-radius:0"></div>'
            f'<div class="obj" style="left:{x+14}px;top:{F-150}px;width:90px;height:32px;border-radius:16px;border-color:#BDBDBB"></div>')
css = f"""
    .clock {{ position:absolute; left:470px; top:690px; width:140px; height:140px; border-radius:50%; border:5px solid #EDEDEB; }}
    .hand {{ position:absolute; left:50%; bottom:50%; border-radius:6px; background:#EDEDEB; transform-origin:50% 100%; }}
    #s2-hh {{ width:9px; height:38px; margin-left:-4.5px; }}
    #s2-mh {{ width:6px; height:54px; margin-left:-3px; }}
    .zz {{ position:absolute; font:700 34px/1 "Inter", sans-serif; color:#8C8C90; }}
"""
body = f"""    <div class="stage" id="s2-stage">
      {bed(80)}{bed(600)}
      <div class="clock"><div class="hand" id="s2-hh"></div><div class="hand" id="s2-mh"></div></div>
      {fig("s2-m", 290, 0.85, "other", floor=1196 + 182 * 0.85)}
      {fig("s2-h", 810, 0.85, "hero", floor=1196 + 182 * 0.85)}
      <div class="pool" id="s2-pool" style="left:810px;top:{F}px"></div>
      <div class="zz" id="s2-z1" style="left:150px;top:1120px">z</div>
      <div class="zz" id="s2-z2" style="left:180px;top:1080px">z</div>
      <div class="zz" id="s2-z3" style="left:212px;top:1036px">Z</div>
      {pill("s2-p5", "05:00", "gold", 540, 860)}
    </div>"""
js = f"""      enter("#s2-stage");
      tl.set(["#s2-m", "#s2-h"], {{ scale: 0.85, rotation: -90 }}, 0);
      pose("s2-m", "stand", 0, 0); pose("s2-h", "stand", 0, 0);
      tl.fromTo("#s2-pool", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.4 }}, {L(sid, wt(17))});
      tl.fromTo("#s2-hh", {{ rotation: 128 }}, {{ rotation: 150, duration: {L(sid, wt(18))}, ease: "power1.inOut" }}, 0);
      tl.fromTo("#s2-mh", {{ rotation: 120 }}, {{ rotation: 720, duration: {L(sid, wt(18))}, ease: "power2.inOut" }}, 0);
      ["#s2-z1", "#s2-z2", "#s2-z3"].forEach((z, i) => {{
        for (let r = 0; r < 3; r++) {{
          const t0 = 0.2 + r * 1.4 + i * 0.35;
          tl.fromTo(z, {{ opacity: 0, y: 0 }}, {{ opacity: 0.9, y: -18, duration: 0.45, ease: "power1.out", immediateRender: false }}, t0);
          tl.to(z, {{ opacity: 0, y: -36, duration: 0.45, ease: "power1.in" }}, t0 + 0.45);
        }}
      }});
      tl.set(["#s2-z1", "#s2-z2", "#s2-z3"], {{ opacity: 0 }}, 0);
      // às cinco: o herói levanta de uma vez
      tl.to("#s2-h", {{ rotation: 0, y: -12, duration: 0.45, ease: "back.out(1.4)" }}, {L(sid, wt(16))});
      pose("s2-h", "akimbo", {L(sid, wt(17))}, 0.3);
      pop("#s2-p5", {L(sid, wt(18))});
      tl.fromTo("#s2-p5", {{ rotation: -4 }}, {{ rotation: 4, duration: 0.08, repeat: 5, yoyo: true, ease: "none", immediateRender: false }}, {L(sid, wt(18)) + 0.2});"""
scenes[sid] = scene_file(sid, css, body, js)

# ---------------------------------------------------------------- 3 gasto: os outros gastam / você guarda
sid = "gasto"
BAG = '<div class="bag" style="left:-12px;top:70px"></div>'
css = f"""
    .bag {{ position:absolute; width:50px; height:56px; border:4px solid #9C9CA0; border-radius:6px 6px 10px 10px; background:rgba(10,10,11,0.6); }}
    .bag::before {{ content:""; position:absolute; left:10px; top:-18px; width:22px; height:16px; border:4px solid #9C9CA0; border-bottom:0; border-radius:12px 12px 0 0; }}
    .note {{ position:absolute; width:58px; height:30px; border:3px solid #A8A8AC; border-radius:5px; font:700 15px/24px "Inter", sans-serif; color:#A8A8AC; text-align:center; }}
    #s3-jar {{ left:770px; top:{F-150}px; width:120px; height:150px; border-radius:14px 14px 30px 30px; }}
    #s3-lid {{ left:782px; top:{F-170}px; width:96px; height:18px; border-radius:6px; }}
"""
notes = "".join(f'<div class="note" id="s3-n{i}" data-layout-ignore style="left:{x}px;top:{y}px">R$</div>'
                for i, (x, y) in enumerate([(150, 1140), (270, 1130), (390, 1150), (200, 1120), (330, 1110), (430, 1130), (240, 1150), (360, 1140)]))
body = f"""    <div class="stage" id="s3-stage">
      {fig("s3-o1", 170, 0.8, "other", extra_rf=BAG)}
      {fig("s3-o2", 300, 0.86, "other", extra_rf=BAG)}
      {fig("s3-o3", 430, 0.8, "other", extra_rf=BAG)}
      {notes}
      <div class="pool" style="left:650px;top:{F}px"></div>
      {fig("s3-h", 650, 0.9, "hero")}
      <div class="obj" id="s3-jar"></div><div class="obj" id="s3-lid"></div>
      <div class="coin" id="s3-coin" style="left:830px;top:1090px"></div>
      {pill("s3-pf", "FIM DE SEMANA", "neg", 300, 900)}
      {pill("s3-pr", "R$ 500", "gold", 650, 872, True)}
    </div>"""
note_js = []
for i in range(8):
    t = L(sid, wt(22)) + i * 0.16
    dx = -120 - (i % 3) * 70
    note_js.append(f'tl.fromTo("#s3-n{i}", {{ opacity: 0, x: 0, y: 0, rotation: 0 }}, '
                   f'{{ opacity: 1, x: {dx * 0.25:.0f}, y: -60, rotation: {-20 + i * 9}, duration: 0.25, ease: "power2.out", immediateRender: false }}, {t:.3f});')
    note_js.append(f'tl.to("#s3-n{i}", {{ opacity: 0, x: {dx}, y: {-420 - (i % 4) * 60}, rotation: {-60 + i * 21}, duration: 1.1, ease: "power1.in" }}, {t + 0.25:.3f});')
js = f"""      enter("#s3-stage");
      ["#s3-o1", "#s3-o2", "#s3-o3"].forEach((s, i) => tl.set(s, {{ scale: [0.8, 0.86, 0.8][i] }}, 0));
      tl.set("#s3-h", {{ scale: 0.9 }}, 0);
      ["s3-o1", "s3-o2", "s3-o3"].forEach(id => pose(id, "carry", 0, 0));
      pose("s3-h", "stand", 0, 0);
      tl.set(".note", {{ opacity: 0 }}, 0);
      {chr(10).join('      ' + l for l in note_js).strip()}
      pop("#s3-pf", {L(sid, wt(25))});
      pose("s3-h", "reach", {L(sid, wt(28))}, 0.3);
      tl.fromTo("#s3-coin", {{ opacity: 0, y: 0 }}, {{ opacity: 1, duration: 0.1, immediateRender: true }}, {L(sid, wt(29))});
      tl.to("#s3-coin", {{ y: {F - 30 - 1090}, duration: 0.35, ease: "power2.in" }}, {L(sid, wt(29)) + 0.1});
      pop("#s3-pr", {L(sid, wt(30))});
      pose("s3-h", "stand", {L(sid, wt(31))}, 0.35);"""
scenes[sid] = scene_file(sid, css, body, js)

# ---------------------------------------------------------------- 4 pouco: um pote quase vazio
sid = "pouco"
css = f"""
    #s4-jar {{ left:380px; top:{F-400}px; width:320px; height:400px; border-width:6px; border-radius:26px 26px 70px 70px; }}
    #s4-lid {{ left:410px; top:{F-440}px; width:260px; height:36px; border-width:6px; border-radius:12px; }}
    #s4-coin {{ left:540px; top:{F-58}px; width:130px; height:40px; margin-left:-65px; }}
"""
body = f"""    <div class="stage" id="s4-stage">
      <div class="pool" style="left:540px;top:{F}px;width:640px;margin-left:-320px;opacity:0.6"></div>
      <div class="obj" id="s4-jar"></div><div class="obj" id="s4-lid"></div>
      <div class="coin" id="s4-coin"></div>
      {pill("s4-p", "R$ 500", "line", 540, 820)}
    </div>"""
js = f"""      enter("#s4-stage");
      tl.fromTo("#s4-stage", {{ scale: 1 }}, {{ scale: 1.05, duration: {DUR[sid]}, ease: "power1.out", transformOrigin: "50% 85%" }}, 0);
      pop("#s4-p", 0.15);"""
scenes[sid] = scene_file(sid, css, body, js)

# ---------------------------------------------------------------- 5 juros: 10 anos de pilhas
sid = "juros"
fv = [500 * ((1.01) ** (12 * y) - 1) / 0.01 for y in range(1, 11)]
counts = [max(1, round(v / 5000)) for v in fv]
stacks = []
for k, n in enumerate(counts):
    x = 300 + k * 68
    coins = "".join(f'<div class="coin" style="left:28px;top:{(n - 1 - c) * 13}px"></div>' for c in range(n))
    h = (n - 1) * 13 + 22
    stacks.append(f'<div class="stack" id="s5-k{k}" style="left:{x - 28}px;top:{F - h}px;width:56px;height:{h}px">{coins}</div>')
css = """
    .stack { position:absolute; }
    #s5-count { font-size:60px; padding:20px 38px 18px; }
"""
body = f"""    <div class="stage" id="s5-stage">
      <div class="pool" id="s5-pool" style="left:820px;top:{F}px;width:520px;margin-left:-260px"></div>
      {fig("s5-h", 170, 0.8, "hero")}
      {"".join(stacks)}
      {pill("s5-p1", "1% AO MÊS", "line", 400, 950)}
      {pill("s5-p2", "10 ANOS", "line", 690, 930)}
      {pill("s5-count", "R$ 0", "gold", 520, 780)}
    </div>"""
stack_js = []
for k in range(10):
    t = L(sid, wt(35)) + k * 0.36
    stack_js.append(f'tl.fromTo("#s5-k{k}", {{ clipPath: "inset(100% -20% 0% -20%)" }}, {{ clipPath: "inset(0% -20% 0% -20%)", duration: 0.32, ease: "power2.out" }}, {t:.3f});')
js = f"""      enter("#s5-stage");
      tl.set("#s5-h", {{ scale: 0.8 }}, 0); pose("s5-h", "stand", 0, 0);
      {chr(10).join('      ' + l for l in stack_js).strip()}
      pop("#s5-p1", {L(sid, wt(39))});
      pop("#s5-p2", {L(sid, wt(43))});
      pose("s5-h", "point", {L(sid, wt(43))}, 0.35);
      tl.fromTo("#s5-pool", {{ opacity: 0.2 }}, {{ opacity: 1, duration: 1.2 }}, {L(sid, wt(45))});
      pop("#s5-count", {L(sid, wt(45))});
      const counter = {{ v: 0 }};
      const el = document.querySelector("#s5-count");
      const fmt = v => "R$ " + Math.round(v).toString().replace(/\\B(?=(\\d{{3}})+(?!\\d))/g, ".");
      tl.fromTo(counter, {{ v: 0 }}, {{ v: {round(fv[-1])}, duration: {round(wt(50) - wt(45), 2)}, ease: "power2.out",
        onUpdate: () => {{ el.textContent = fmt(counter.v); }} }}, {L(sid, wt(45)) + 0.05});
      tl.fromTo("#s5-count", {{ scale: 1 }}, {{ scale: 1.08, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {L(sid, wt(50))});
      pose("s5-h", "victory", {L(sid, wt(50))}, 0.35);"""
scenes[sid] = scene_file(sid, css, body, js)

# ---------------------------------------------------------------- 6 sorte x rotina
sid = "sorte"
cells = []
for r in range(5):
    for c in range(6):
        cells.append(f'<div class="cell" id="s6-c{r * 6 + c}" style="left:{14 + c * 40}px;top:{46 + r * 40}px"><div class="tick"></div></div>')
css = f"""
    #s6-cal {{ position:absolute; left:612px; top:592px; width:270px; height:258px; border:4px solid #EDEDEB; border-radius:14px; }}
    #s6-cal::before {{ content:""; position:absolute; left:0; right:0; top:30px; border-top:3px solid #EDEDEB; }}
    .cell {{ position:absolute; width:32px; height:32px; border-radius:7px; border:2px solid #5A5A5E; }}
    .tick {{ position:absolute; inset:-2px; border-radius:7px; background:{GOLD}; opacity:0; }}
    .tick::after {{ content:""; position:absolute; left:11px; top:5px; width:7px; height:14px; border:solid #0B0B0C; border-width:0 4px 4px 0; transform:rotate(45deg); }}
"""
body = f"""    <div class="stage" id="s6-stage">
      {fig("s6-o1", 170, 0.82, "other")}
      {fig("s6-o2", 290, 0.86, "other")}
      {fig("s6-o3", 410, 0.82, "other")}
      <div class="pool" style="left:745px;top:{F}px"></div>
      {fig("s6-h", 745, 1.0, "hero")}
      <div id="s6-cal">{"".join(cells)}</div>
      {pill("s6-ps", "SORTE?", "neg", 290, 905)}
      {pill("s6-pr", "ROTINA", "gold", 745, 862, True)}
    </div>"""
js = f"""      enter("#s6-stage");
      ["#s6-o1", "#s6-o2", "#s6-o3"].forEach((s, i) => tl.set(s, {{ scale: [0.82, 0.86, 0.82][i] }}, 0));
      tl.set("#s6-h", {{ scale: 1.0 }}, 0);
      ["s6-o1", "s6-o2", "s6-o3", "s6-h"].forEach(id => pose(id, "stand", 0, 0));
      ["s6-o1", "s6-o2", "s6-o3"].forEach((id, i) => pose(id, "point", {L(sid, wt(52))} + i * 0.08, 0.3));
      pop("#s6-ps", {L(sid, wt(56))});
      tl.to(".tick", {{ opacity: 1, duration: 0.08, stagger: {round((wt(62) - wt(57)) / 30, 3)}, ease: "none" }}, {L(sid, wt(57))});
      pose("s6-h", "akimbo", {L(sid, wt(62)) - 0.15}, 0.3);
      pop("#s6-pr", {L(sid, wt(62))});"""
scenes[sid] = scene_file(sid, css, body, js)

# ---------------------------------------------------------------- 7 pressa x constância (escada)
sid = "pressa"
pts = [(450, F)]
for k in range(5):
    x0, y0 = 450 + k * 100, F - k * 50
    pts += [(x0, y0 - 50), (x0 + 100, y0 - 50)]
pts.append((1080, F - 250))
poly = " ".join(f"{x},{y}" for x, y in pts)
css = """
    #s7-stairs { position:absolute; left:0; top:0; width:1080px; height:1330px; overflow:visible; }
"""
HS = 0.72
body = f"""    <div class="stage" id="s7-stage">
      <svg id="s7-stairs" viewBox="0 0 1080 1330"><polyline points="{poly}" fill="none" stroke="#EDEDEB" stroke-width="5" stroke-linejoin="round" stroke-linecap="round"/></svg>
      {fig("s7-r", -160, HS, "other")}
      <div class="pool" id="s7-pool" style="left:300px;top:{F}px"></div>
      {fig("s7-h", 300, HS, "hero")}
      {pill("s7-pp", "PRESSA", "neg", 300, 930)}
      {pill("s7-pc", "CONSTÂNCIA", "gold", 690, 740)}
    </div>"""
run_js = []
t_run0, t_run1 = L(sid, wt(63)) + 0.1, L(sid, wt(67)) - 0.05
n = int((t_run1 - t_run0) / 0.12)
for i in range(n):
    run_js.append(f'pose("s7-r", "{"run1" if i % 2 == 0 else "run2"}", {t_run0 + i * 0.12:.3f}, 0.11, "none");')
hop_js = []
t_h = L(sid, wt(68))
for k in range(4):
    t = t_h + k * 0.34
    hop_js.append(f'pose("s7-h", "crouch", {t:.3f}, 0.1, "power2.out"); pose("s7-h", "stand", {t + 0.12:.3f}, 0.16, "power2.out");')
    hop_js.append(f'tl.to("#s7-h", {{ x: {(k + 2) * 100}, duration: 0.3, ease: "power1.inOut" }}, {t + 0.04:.3f});')
    hop_js.append(f'tl.to("#s7-h", {{ y: {-(k + 1) * 50 - 34}, duration: 0.15, ease: "power2.out" }}, {t + 0.04:.3f});')
    hop_js.append(f'tl.to("#s7-h", {{ y: {-(k + 1) * 50}, duration: 0.15, ease: "power2.in" }}, {t + 0.19:.3f});')
js = f"""      enter("#s7-stage");
      tl.set(["#s7-r", "#s7-h"], {{ scale: {HS} }}, 0);
      pose("s7-r", "stand", 0, 0); pose("s7-h", "stand", 0, 0);
      tl.fromTo("#s7-r", {{ x: 0, rotation: 8 }}, {{ x: 560, rotation: 14, duration: {t_run1 - t_run0:.3f}, ease: "power2.in" }}, {t_run0:.3f});
      {chr(10).join('      ' + l for l in run_js).strip()}
      tl.to("#s7-r", {{ rotation: 84, x: 640, y: -10, duration: 0.3, ease: "power2.in" }}, {t_run1:.3f});
      pose("s7-r", "fallen", {t_run1:.3f}, 0.3);
      pop("#s7-pp", {L(sid, wt(67))});
      tl.to("#s7-pool", {{ x: 500, y: -200, duration: 1.4, ease: "power1.inOut" }}, {t_h:.3f});
      {chr(10).join('      ' + l for l in hop_js).strip()}
      pop("#s7-pc", {L(sid, wt(70))});"""
scenes[sid] = scene_file(sid, css, body, js)

# ---------------------------------------------------------------- 8 liberdade
sid = "liberdade"
spark_pos = [(330, 930), (760, 900), (260, 1150), (830, 1120), (420, 820), (680, 1240)]
sparks = "".join(f'<div class="spark" id="s8-s{i}" style="left:{x}px;top:{y}px"></div>' for i, (x, y) in enumerate(spark_pos))
css = f"""
    #s8-ring {{ position:absolute; left:{540 - 290}px; top:{F - 210 - 290}px; width:580px; height:580px; border-radius:50%;
      border:3px solid rgba(242,181,60,0.75); box-shadow: 0 0 60px rgba(242,181,60,0.22), inset 0 0 60px rgba(242,181,60,0.12); }}
    .spark {{ position:absolute; width:26px; height:26px; margin:-13px 0 0 -13px; background:{GOLD};
      clip-path: polygon(50% 0%, 61% 39%, 100% 50%, 61% 61%, 50% 100%, 39% 61%, 0% 50%, 39% 39%); }}
"""
body = f"""    <div class="stage" id="s8-stage">
      <div id="s8-ring"></div>
      <div class="pool" id="s8-pool" style="left:540px;top:{F}px;width:620px;margin-left:-310px"></div>
      {fig("s8-h", 540, 1.05, "hero")}
      {sparks}
      {pill("s8-pl", "LIBERDADE", "gold", 540, 770)}
    </div>"""
js = f"""      enter("#s8-stage");
      tl.set("#s8-h", {{ scale: 1.05 }}, 0); pose("s8-h", "stand", 0, 0);
      tl.fromTo("#s8-pool", {{ opacity: 0.35 }}, {{ opacity: 1, duration: 0.6 }}, {L(sid, wt(73))});
      tl.fromTo("#s8-ring", {{ scale: 0.55, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.7, ease: "expo.out" }}, {L(sid, wt(73))});
      pose("s8-h", "victory", {L(sid, wt(73)) - 0.1}, 0.4, "back.out(1.3)");
      tl.fromTo(".spark", {{ scale: 0, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.3, ease: "back.out(2)", stagger: 0.07 }}, {L(sid, wt(73)) + 0.1});
      pop("#s8-pl", {L(sid, wt(73))});
      tl.fromTo("#s8-stage", {{ scale: 1 }}, {{ scale: 1.03, duration: {DUR[sid] - L(sid, wt(73)):.2f}, ease: "power1.out", transformOrigin: "50% 75%" }}, {L(sid, wt(73))});"""
scenes[sid] = scene_file(sid, css, body, js)

# ---------------------------------------------------------------- legendas (palavra por palavra)
cap_groups, cap_js = [], []
for gi, (l1, l2, style, keys) in enumerate(CAPTIONS):
    s0, s1 = START[SCENES[gi]], START[SCENES[gi]] + DUR[SCENES[gi]]
    def words_html(rng, cls):
        if not rng:
            return ""
        spans = []
        for i in range(rng[0], rng[1] + 1):
            spans.append(f'<span class="w" id="w{i}">{WORDS[i]["text"]}</span>')
            target = keys.get(i, INK)
            cap_js.append(f'tl.to("#w{i}", {{ color: "{target}", duration: 0.1, ease: "none" }}, {wt(i)});')
            cap_js.append(f'tl.fromTo("#w{i}", {{ filter: "blur(4px)" }}, {{ filter: "blur(0px)", duration: 0.12, ease: "power2.out", immediateRender: false }}, {wt(i)});')
        return f'<div class="{cls}">{" ".join(spans)}</div>'
    cap_groups.append(
        f'    <div class="cap clip" id="cap{gi}" data-start="{s0}" data-duration="{round(s1 - s0, 3)}" data-track-index="0">'
        f'{words_html(l1, "l1")}{words_html(l2, "l2 " + style)}</div>')
captions = f"""<template>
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
{chr(10).join(cap_groups)}
  </div>
  <script>
    (function () {{
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join('      ' + l for l in cap_js)}
      window.__timelines["legendas"] = tl;
    }})();
  </script>
</template>
"""

# ---------------------------------------------------------------- palco de fundo (skyline em SVG)
def skyline(seed, n, hmin, hmax, fill, win, base):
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

os.makedirs(os.path.join(ROOT, "assets"), exist_ok=True)
open(os.path.join(ROOT, "assets/skyline-longe.svg"), "w").write(skyline(3, 18, 380, 760, "#1C1C1F", "#26262A", 1180))
open(os.path.join(ROOT, "assets/skyline-perto.svg"), "w").write(skyline(9, 10, 200, 520, "#202024", "#2C2C31", 1180))

# ---------------------------------------------------------------- áudio
SFX = [  # (id, arquivo, início, volume, duração)
    ("sfx-pop-mot", "pop", wt(5) + 0.033 - 0.12, 0.40, 0.6),
    ("sfx-pop-dis", "pop", wt(8) + 0.033 - 0.12, 0.55, 0.6),
    ("sfx-alarme", "alarme", wt(18) + 0.033 - 0.52, 0.30, 1.04),
    ("sfx-pop-5", "pop", wt(18) + 0.033 - 0.12, 0.45, 0.6),
    ("sfx-pop-fim", "pop", wt(25) + 0.033 - 0.12, 0.40, 0.6),
    ("sfx-moeda", "moeda", START["gasto"] + L("gasto", wt(29)) + 0.45 + 0.033 - 0.088, 0.45, 1.8),
    ("sfx-pop-500", "pop", wt(30) + 0.033 - 0.12, 0.45, 0.6),
]
for k in range(10):
    SFX.append((f"sfx-tick-{k}", "key-press", wt(35) + k * 0.36 + 0.033 - 0.076, 0.9, 0.35))
SFX += [
    ("sfx-pop-cnt", "pop", wt(45) + 0.033 - 0.12, 0.5, 0.6),
    ("sfx-impacto", "impact-bass-1", wt(50) + 0.033 - 0.073, 0.32, 2.0),
    ("sfx-pop-sorte", "pop", wt(56) + 0.033 - 0.12, 0.45, 0.6),
    ("sfx-pop-rotina", "pop", wt(62) + 0.033 - 0.12, 0.5, 0.6),
    ("sfx-whoosh", "whoosh-short", START["pressa"] + 0.1, 0.45, 0.55),
    ("sfx-pop-pressa", "pop", wt(67) + 0.033 - 0.12, 0.45, 0.6),
    ("sfx-pop-const", "pop", wt(70) + 0.033 - 0.12, 0.5, 0.6),
    ("sfx-brilho", "sparkle", wt(73) + 0.033 - 0.027, 0.35, 1.8),
]
lanes_end, sfx_html = {}, []
for sid_, f, t0, vol, d in sorted(SFX, key=lambda s: s[2]):
    lane = 5
    while lanes_end.get(lane, -1) > t0:
        lane += 1
    lanes_end[lane] = t0 + d
    sfx_html.append(f'      <audio id="{sid_}" class="clip" src="assets/audio/{f}.mp3" data-start="{t0:.3f}" '
                    f'data-duration="{d}" data-track-index="{lane}" data-volume="{vol}"></audio>')

hosts = []
for i, s in enumerate(SCENES):
    hosts.append(f'''      <div id="{s}" data-composition-id="{s}" data-composition-src="compositions/{s}.html" data-start="{START[s]}"
        data-duration="{DUR[s]}" data-track-index="1" data-track-kind="graphics" data-width="{W}" data-height="{H}" style="z-index:{i + 2}"></div>''')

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

      <audio id="narracao" class="clip" src="assets/audio/narracao.mp3" data-start="{OFF}" data-duration="32.03" data-track-index="3" data-volume="1"></audio>
      <audio id="trilha" class="clip" src="assets/audio/trilha.mp3" data-start="0" data-duration="34" data-track-index="4" data-volume="0.22" data-fade-out="1.2"></audio>
{chr(10).join(sfx_html)}
    </div>
    <script>
      window.__timelines = window.__timelines || {{}};
      const tl = gsap.timeline({{ paused: true }});
      tl.fromTo("#sky-far", {{ x: 0 }}, {{ x: -30, duration: {END}, ease: "none" }}, 0);
      tl.fromTo("#sky-near", {{ x: 0 }}, {{ x: -70, duration: {END}, ease: "none" }}, 0);
      tl.fromTo("#fade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, ease: "power2.in" }}, {END - 0.5});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
"""

os.makedirs(os.path.join(ROOT, "compositions"), exist_ok=True)
for s, html in scenes.items():
    open(os.path.join(ROOT, "compositions", f"{s}.html"), "w").write(html)
open(os.path.join(ROOT, "compositions", "legendas.html"), "w").write(captions)
open(os.path.join(ROOT, "index.html"), "w").write(index)
print("cenas:", {s: (START[s], DUR[s]) for s in SCENES})
