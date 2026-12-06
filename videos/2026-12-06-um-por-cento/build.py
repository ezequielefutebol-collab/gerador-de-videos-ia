#!/usr/bin/env python3
"""1% melhor por dia (formato video-bonecos com gancho-pergunta, laço aberto, quebra de padrão e pergunta para comentários).
MODELO da rotina diária. `python3 build.py` regenera index.html e compositions/."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "../../tools"))
from bonecos import *  # noqa: E402,F403

V = Video(HERE, off=0.2, tail=2.6)
wt, L = V.wt, V.L
V.plan(["gancho", "sem", "promessa", "nada", "conta", "melhor", "pior", "pequenos", "comenta"],
       [10, 16, 26, 35, 40, 57, 69, 77])

CAPTIONS = [
    (None, (0, 9), "big", {2: GOLD, 3: GOLD, 4: GOLD, 5: GOLD}),           # 0 gancho-pergunta (aceso no frame 0)
    (None, (10, 15), "big", {}),
    ((16, 20), (21, 25), "big", {}),                                         # laço aberto
    ((26, 30), (31, 34), "big", {}),
    (None, (35, 39), "big", {38: GOLD}),                                     # quebra de padrão
    ((40, 48), (49, 56), "big", {52: GOLD, 53: GOLD, 54: GOLD, 55: GOLD}),  # resposta
    ((57, 63), (64, 68), "big", {61: RED, 68: RED}),
    ((69, 73), (74, 76), "big", {76: GOLD}),
    ((77, 88), (89, 91), "big", {89: GOLD}),                                 # pergunta para comentários
]

# ---------------------------------------------------------------- 1 gancho: a pergunta
sid = "gancho"
body = f"""    <div class="stage" id="s1-stage">
      {qmark("s1-q", 540, 620, 420)}
      {pool(540, pid="s1-pool")}
      {fig("s1-h", 540, 1.0)}
    </div>"""
js = f"""      tl.set("#s1-h", {{ scale: 1 }}, 0); pose("s1-h", "crossed", 0, 0);
      tl.fromTo("#s1-q", {{ scale: 0.92, rotation: -6 }}, {{ scale: 1.04, rotation: 4, duration: {V.dur[sid]}, ease: "none" }}, 0);
      tl.fromTo("#s1-stage", {{ scale: 1 }}, {{ scale: 1.04, duration: {V.dur[sid]}, ease: "none", transformOrigin: "50% 80%" }}, 0);"""
V.scene(sid, "", body, js)

# ---------------------------------------------------------------- 2 sem: talento, sorte, virada (riscados)
sid = "sem"
css = """    .pill.neg.strike { text-decoration: line-through; text-decoration-thickness: 4px; }
"""
body = f"""    <div class="stage" id="s2-stage">
      {pool(680, pid="s2-pool")}
      {fig("s2-h", 680, 1.0)}
      {pill("s2-p1", "TALENTO", "neg strike", 300, 760)}
      {pill("s2-p2", "SORTE", "neg strike", 300, 866)}
      {pill("s2-p3", "VIRADA", "neg strike", 300, 972)}
    </div>"""
js = f"""      enter("#s2-stage");
      tl.set("#s2-h", {{ scale: 1 }}, 0); pose("s2-h", "crossed", 0, 0);
      pop("#s2-p1", {L(sid, wt(11))}); pop("#s2-p2", {L(sid, wt(13))}); pop("#s2-p3", {L(sid, wt(15))});
      pose("s2-h", "akimbo", {L(sid, wt(15))}, 0.3);"""
V.scene(sid, css, body, js)
for i, w in ((1, 11), (2, 13), (3, 15)):
    V.add_sfx(f"sfx-pop-sem{i}", "pop", wt(w), 0.12, 0.4, 0.6)

# ---------------------------------------------------------------- 3 promessa: a resposta é pequena demais para ver
sid = "promessa"
css = f"""
    #s3-dot {{ position:absolute; left:{700 - 9}px; top:{F - 18}px; width:18px; height:18px; border-radius:4px; background:{GOLD};
      box-shadow:0 0 16px rgba(242,181,60,0.5); }}
    #s3-lens {{ position:absolute; left:{700 - 110}px; top:{F - 300}px; width:220px; height:220px; border-radius:50%; border:8px solid #EDEDEB;
      background:rgba(255,255,255,0.04); transform-origin:50% 50%; }}
    #s3-lens::after {{ content:""; position:absolute; left:170px; top:190px; width:16px; height:110px; border-radius:8px; background:#EDEDEB;
      transform:rotate(-40deg); transform-origin:50% 0; }}
"""
body = f"""    <div class="stage" id="s3-stage">
      {fig("s3-o1", -120, 0.8, "other")}
      {fig("s3-o2", -260, 0.84, "other")}
      {pool(420)}
      {fig("s3-h", 420, 0.95)}
      <div id="s3-dot"></div>
      <div id="s3-lens"></div>
    </div>"""
js = f"""      enter("#s3-stage");
      tl.set(["#s3-o1"], {{ scale: 0.8 }}, 0); tl.set(["#s3-o2"], {{ scale: 0.84 }}, 0); tl.set("#s3-h", {{ scale: 0.95 }}, 0);
      pose("s3-h", "point", 0, 0); pose("s3-o1", "run1", 0, 0); pose("s3-o2", "run2", 0, 0);
      tl.fromTo("#s3-lens", {{ scale: 0.4, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.4, ease: "back.out(1.6)" }}, {L(sid, wt(19))});
      tl.fromTo(["#s3-o1", "#s3-o2"], {{ x: 0 }}, {{ x: 1500, duration: {V.dur[sid] - 0.2:.2f}, ease: "none" }}, 0.1);
      for (let i = 0; i < {int((V.dur[sid] - 0.2) / 0.22)}; i++) {{
        pose("s3-o1", i % 2 ? "run1" : "run2", 0.1 + i * 0.22, 0.2, "none");
        pose("s3-o2", i % 2 ? "run2" : "run1", 0.1 + i * 0.22, 0.2, "none");
      }}"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-lupa", "whoosh-short", wt(19), 0.162, 0.3, 0.55)

# ---------------------------------------------------------------- 4 nada: um bloquinho que ninguém vê
sid = "nada"
css = f"""
    #s4-block {{ position:absolute; left:600px; top:{F - 22}px; width:64px; height:22px; border-radius:5px; background:{GOLD};
      box-shadow:0 0 20px rgba(242,181,60,0.35); transform-origin:50% 100%; }}
"""
body = f"""    <div class="stage" id="s4-stage">
      {fig("s4-o1", 170, 0.8, "other")}
      {fig("s4-o2", 290, 0.84, "other")}
      {fig("s4-o3", 880, 0.8, "other")}
      {pool(540)}
      {fig("s4-h", 520, 1.0)}
      <div id="s4-block"></div>
      {pill("s4-p1", "+1%", "gold", 632, 1176, True)}
      {pill("s4-p0", "0 APLAUSOS", "line", 300, 905)}
    </div>"""
js = f"""      enter("#s4-stage");
      ["#s4-o1", "#s4-o2", "#s4-o3"].forEach((s, i) => tl.set(s, {{ scale: [0.8, 0.84, 0.8][i] }}, 0));
      tl.set("#s4-h", {{ scale: 1 }}, 0);
      ["s4-o1", "s4-o2", "s4-o3"].forEach(id => pose(id, "crossed", 0, 0));
      pose("s4-h", "reach", 0, 0);
      tl.fromTo("#s4-block", {{ scaleY: 0 }}, {{ scaleY: 1, duration: 0.3, ease: "back.out(2)" }}, 0.1);
      pop("#s4-p1", {L(sid, wt(28))});
      pose("s4-h", "stand", {L(sid, wt(30))}, 0.3);
      pop("#s4-p0", {L(sid, wt(33))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-1", "pop", wt(28), 0.12, 0.45, 0.6)
V.add_sfx("sfx-pop-0", "pop", wt(33), 0.12, 0.45, 0.6)

# ---------------------------------------------------------------- 5 conta: quebra de padrão (flash + fórmula)
sid = "conta"
css = f"""
    #s5-flash {{ position:absolute; inset:0; background:#F4F4F2; }}
    #s5-form {{ position:absolute; left:140px; width:800px; top:700px; text-align:center; font:400 150px/1 "Archivo Black", sans-serif;
      color:{GOLD}; text-shadow:0 0 50px rgba(242,181,60,0.3); }}
    #s5-form sup {{ font-size:70px; vertical-align:top; position:relative; top:-6px; }}
"""
body = f"""    <div class="stage" id="s5-stage">
      <div id="s5-form">1,01<sup>365</sup></div>
      {pool(540)}
      {fig("s5-h", 540, 0.85)}
    </div>
    <div id="s5-flash"></div>"""
js = f"""      tl.set("#s5-h", {{ scale: 0.85 }}, 0); pose("s5-h", "point", 0, 0);
      tl.fromTo("#s5-flash", {{ opacity: 1 }}, {{ opacity: 0, duration: 0.35, ease: "power2.out" }}, 0);
      tl.fromTo("#s5-form", {{ scale: 1.25, opacity: 0, filter: "blur(10px)" }}, {{ scale: 1, opacity: 1, filter: "blur(0px)", duration: 0.35, ease: "expo.out" }}, 0.15);
      tl.fromTo("#s5-stage", {{ scale: 1.06 }}, {{ scale: 1, duration: 0.5, ease: "power3.out", transformOrigin: "50% 50%" }}, 0);"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-flash", "whoosh-short", V.start[sid], 0.162, 0.5, 0.55)

# ---------------------------------------------------------------- 6 melhor: a curva de 1,01^dias (a resposta)
sid = "melhor"
X0, X1, Y0, Y1 = 220, 860, 1250, 720
pts = []
for d in range(0, 366, 5):
    v = 1.01 ** d
    pts.append(f"{X0 + (X1 - X0) * d / 365:.1f},{Y0 - (Y0 - Y1) * (v - 1) / (1.01 ** 365 - 1):.1f}")
css = """
    #s6-chart { position:absolute; left:0; top:0; width:1080px; height:1330px; overflow:visible; }
    #s6-count { font-size:58px; padding:18px 36px 16px; }
"""
body = f"""    <div class="stage" id="s6-stage">
      <svg id="s6-chart" viewBox="0 0 1080 1330">
        <polyline points="{X0},{Y1 - 30} {X0},{Y0} {X1 + 30},{Y0}" fill="none" stroke="#8C8C90" stroke-width="4" stroke-linecap="round" stroke-linejoin="round"/>
        <polyline id="s6-curve" points="{' '.join(pts)}" fill="none" stroke="{GOLD}" stroke-width="8" stroke-linecap="round" stroke-linejoin="round"/>
      </svg>
      {fig("s6-h", 130, 0.62)}
      {pill("s6-pd", "365 DIAS", "line", 660, 1172)}
      {pill("s6-count", "1,0x", "gold", 430, 760)}
    </div>"""
js = f"""      enter("#s6-stage");
      tl.set("#s6-h", {{ scale: 0.62 }}, 0); pose("s6-h", "stand", 0, 0);
      const cv = document.querySelector("#s6-curve"); const len = cv.getTotalLength();
      tl.fromTo(cv, {{ strokeDasharray: len, strokeDashoffset: len }}, {{ strokeDashoffset: 0, duration: {wt(49) - wt(41):.2f}, ease: "power1.in" }}, {L(sid, wt(41))});
      pop("#s6-pd", {L(sid, wt(47))});
      pose("s6-h", "point", {L(sid, wt(49))}, 0.3);
      pop("#s6-count", {L(sid, wt(49))});
      const c6 = {{ v: 1 }}; const el6 = document.querySelector("#s6-count");
      tl.fromTo(c6, {{ v: 1 }}, {{ v: 37.8, duration: {wt(56) - wt(50):.2f}, ease: "power2.in",
        onUpdate: () => {{ el6.textContent = c6.v.toFixed(1).replace(".", ",") + "x"; }} }}, {L(sid, wt(50))});
      tl.fromTo("#s6-count", {{ scale: 1 }}, {{ scale: 1.1, duration: 0.12, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {L(sid, wt(56))});
      pose("s6-h", "victory", {L(sid, wt(56)) - 0.05}, 0.35);"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-pop-365", "pop", wt(47), 0.12, 0.4, 0.6)
V.add_sfx("sfx-pop-cnt", "pop", wt(49), 0.12, 0.5, 0.6)
V.add_sfx("sfx-impacto", "impact-bass-1", wt(56), 0.073, 0.3, 2.0)

# ---------------------------------------------------------------- 7 pior: a bateria que esvazia
sid = "pior"
css = f"""
    #s7-gauge {{ position:absolute; left:560px; top:760px; width:150px; height:{F - 760}px; border:5px solid #EDEDEB; border-radius:34px; overflow:hidden; }}
    #s7-fill {{ position:absolute; left:8px; right:8px; bottom:8px; top:8px; border-radius:24px; background:{RED}; transform-origin:50% 100%; }}
    #s7-count {{ font-size:46px; }}
"""
body = f"""    <div class="stage" id="s7-stage">
      {fig("s7-o", 330, 0.86, "other")}
      <div id="s7-gauge"><div id="s7-fill"></div></div>
      {pill("s7-count", "1,00x", "neg", 635, 680)}
    </div>"""
js = f"""      enter("#s7-stage");
      tl.set("#s7-o", {{ scale: 0.86 }}, 0); pose("s7-o", "stand", 0, 0);
      tl.set("#s7-fill", {{ scaleY: 1 }}, 0);
      pop("#s7-count", 0.1);
      tl.to("#s7-fill", {{ scaleY: 0.03, duration: {wt(68) - wt(61):.2f}, ease: "power2.out" }}, {L(sid, wt(61))});
      const c7 = {{ v: 1 }}; const el7 = document.querySelector("#s7-count");
      tl.fromTo(c7, {{ v: 1 }}, {{ v: 0.03, duration: {wt(68) - wt(61):.2f}, ease: "power2.out",
        onUpdate: () => {{ el7.textContent = c7.v.toFixed(2).replace(".", ",") + "x"; }} }}, {L(sid, wt(61))});
      pose("s7-o", "crouch", {L(sid, wt(66))}, 0.6, "power2.inOut");
      tl.to("#s7-o", {{ y: 30, duration: 0.6, ease: "power2.inOut" }}, {L(sid, wt(66))});"""
V.scene(sid, css, body, js)
V.add_sfx("sfx-erro", "error", wt(68), 0.745, 0.25, 1.6)

# ---------------------------------------------------------------- 8 pequenos: página, flexão, real
sid = "pequenos"
css = f"""
    .card {{ position:absolute; left:300px; width:480px; height:96px; border:4px solid #EDEDEB; border-radius:20px; background:rgba(10,10,11,0.85); }}
    .card .t {{ position:absolute; left:120px; top:28px; font:400 36px/1 "Archivo Black", sans-serif; color:{INK}; }}
    .ico {{ position:absolute; left:26px; top:18px; width:66px; height:52px; }}
    .book::before, .book::after {{ content:""; position:absolute; top:4px; width:28px; height:44px; border:4px solid {GOLD}; border-radius:4px; }}
    .book::before {{ left:2px; }} .book::after {{ left:32px; }}
    .bell::before {{ content:""; position:absolute; left:8px; top:22px; width:50px; height:8px; border-radius:4px; background:{GOLD}; }}
    .bell::after {{ content:""; position:absolute; left:0; top:8px; width:58px; height:28px; border-left:12px solid {GOLD}; border-right:12px solid {GOLD}; border-radius:4px; box-sizing:border-box; }}
    .ico .coin {{ left:33px; top:16px; width:58px; height:22px; }}
"""
cards = [("s8-c1", 660, "book", "1 PÁGINA"), ("s8-c2", 778, "bell", "1 FLEXÃO"), ("s8-c3", 896, "", "R$ 1")]
body = f"""    <div class="stage" id="s8-stage">
      {"".join(f'<div class="card" id="{cid}" style="top:{y}px"><div class="ico {cls}">{"" if cls else '<div class="coin"></div>'}</div><div class="t">{t}</div></div>' for cid, y, cls, t in cards)}
      {pool(540)}
      {fig("s8-h", 540, 0.72)}
    </div>"""
js = f"""      enter("#s8-stage");
      tl.set("#s8-h", {{ scale: 0.72 }}, 0); pose("s8-h", "stand", 0, 0);
      pop("#s8-c1", {L(sid, wt(69))}); pop("#s8-c2", {L(sid, wt(72))}); pop("#s8-c3", {L(sid, wt(74))});
      pose("s8-h", "crouch", {L(sid, wt(72))}, 0.18); pose("s8-h", "stand", {L(sid, wt(72)) + 0.22}, 0.2);
      pose("s8-h", "akimbo", {L(sid, wt(76))}, 0.3);"""
V.scene(sid, css, body, js)
for i, w in ((1, 69), (2, 72), (3, 74)):
    V.add_sfx(f"sfx-pop-c{i}", "pop", wt(w), 0.12, 0.45, 0.6)

# ---------------------------------------------------------------- 9 comenta: a pergunta para os comentários
sid = "comenta"
body = f"""    <div class="stage" id="s9-stage">
      {comment("s9-c", "Qual é o seu 1% de hoje?", 560, 700, 640)}
      {pool(300, pid="s9-pool")}
      {fig("s9-h", 300, 0.9)}
    </div>"""
js = f"""      enter("#s9-stage");
      tl.set("#s9-h", {{ scale: 0.9 }}, 0); pose("s9-h", "stand", 0, 0);
      tl.fromTo("#s9-c", {{ scale: 0.5, opacity: 0 }}, {{ scale: 1, opacity: 1, duration: 0.45, ease: "back.out(1.7)" }}, {L(sid, wt(79))});
      pose("s9-h", "point", {L(sid, wt(79)) + 0.1}, 0.3);
      tl.fromTo("#s9-pool", {{ opacity: 0.4 }}, {{ opacity: 1, duration: 0.5 }}, {L(sid, wt(89))});
      tl.fromTo("#s9-c", {{ scale: 1 }}, {{ scale: 1.05, duration: 0.14, yoyo: true, repeat: 1, ease: "power2.out", immediateRender: false }}, {L(sid, wt(89))});"""
V.scene(sid, "", body, js)
V.add_sfx("sfx-comentario", "notification", wt(79), 0.229, 0.35, 2.4)

print(V.write(CAPTIONS, music_dur=33.6, narr_dur=31.1, narr_vol=0.85, music_vol=0.2, fade=False))
