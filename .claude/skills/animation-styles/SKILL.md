---
name: animation-styles
description: Cria vídeos curtos animados (MP4, mudos) em 39 estilos desenhados em código com Remotion (pixel art, papercut, ukiyo-e, whiteboard, aquarela, claymation, silent film, hologram HUD etc.), sem modelo de imagem/vídeo. Use quando o usuário pedir "faça um vídeo de [ideia] no estilo [estilo]", "anime isso em pixel art", "agora faz em aquarela", quiser ver/comparar/escolher estilos de animação, ou citar animation-styles.
---

# animation-styles (versão nativa para este ambiente)

Projeto Remotion com 39 estilos. Tudo fica **dentro deste repositório** (persistente via git), não em `~/.claude/skills`:

| Pasta | O que é |
|---|---|
| `animation-styles/` | Referência intocável: os 39 estilos originais (upstream `deenukhan/animation-styles`, MIT, ver `animation-styles/VENDORED.md`). Nunca editar nem criar filmes aqui. |
| `animation-films/` | Pasta de trabalho: os filmes do usuário em `src/films/`, registrados em `src/films/index.ts`. |
| `animation-films/renders/` | MP4s finais entregues (versionados). `out/` é rascunho e fica fora do git. |

Referência completa (só se precisar de detalhe): `animation-styles/SKILL.md`. Esta skill prevalece onde divergir.

## 0. Primeira vez na sessão (o container é efêmero)
```bash
cd animation-films && [ -d node_modules ] || npm install     # ~1 min
```
O Chrome e o proxy já estão resolvidos em `remotion.config.ts` + `scripts/chrome-via-proxy.sh`: usa o Chromium pré-instalado (`/opt/pw-browsers/chromium_headless_shell`) e passa o Chrome pelo `HTTPS_PROXY` (o Remotion força `--no-proxy-server`, o que quebrava as Google Fonts). Não desligue verificação TLS. Se `animation-films/` não existir: `node animation-styles/scripts/new-project.mjs animation-films` e `npm install`.

## Regra de uso de contexto (obrigatória)
**Nunca carregue os 39 estilos no contexto de uma vez.** Não leia `src/styles/**` inteiro, nem o README de 34 KB, nem o `catalog.ts` todo.
1. **Estilo não especificado?** Rode `npm run list` (uma linha por estilo), sugira 3 que combinem com a ideia e pergunte. Para *mostrar* os estilos, envie as folhas prontas `animation-styles/gallery/estilos-1..4.jpg` (frame 75 de cada estilo, com legenda); fotos individuais em `animation-styles/gallery/<NN>-<slug>.jpg`. Não precisa renderizar.
2. **Estilo escolhido:** ache só o arquivo dele: `grep -n '"<slug>"' src/catalog.ts` → o campo de arquivo (ex. `screens/pixel.tsx`) → leia **apenas** `src/styles/<arquivo>` e os helpers que ele importa. Para refazer uma ideia que já existe, leia também `src/films/<ideia>-shapes.ts`.
3. Mapeamento solto: "8-bit" → 64 pixel-art-rpg, "giz" → 02 chalkboard, "japonês" → 33 ukiyo-e, "massinha" → 62 claymation, "filme antigo" → 70/71, "sci-fi" → 84 hologram-hud, "papel recortado" → 24 red-papercut.

## Fluxo: "vídeo de 5 s de <ideia> no estilo <estilo>"
Trabalhe em `animation-films/` e não pare para perguntar, a não ser que a ideia esteja ambígua.
1. **Beats:** mapeie a ideia nos 6 tempos fixos de `src/story.ts` (150 frames, 30 fps, 1080×1350) numa tabela curta, mostre ao usuário e continue:
   0–24 ator entra pela direita · 24–42 se prepara (inclina) · 42–96 ação principal (o "despejar", `stream`) · 44–100 resultado cresce (`level` 0→1) · 96–126 ator sai · 104–150 consequência (o "vapor", `steam[]`).
2. **Formas:** `src/films/<ideia>-shapes.ts` com os objetos em coordenadas de `P` (recipiente centrado em x 540 com borda em y≈800; ator em repouso em (796, 324), "bico" no ponto local (−251, −62)) e a tabela de beats no topo.
3. **Filme:** copie o componente do estilo para `src/films/<ideia>-<estilo>.tsx` e troque as **formas**, não o timing nem a linguagem visual (paleta, texturas, filtros, motion: em passos para mídia artesanal, suave para digital). Registre em `src/films/index.ts` com id `<ideia>-<estilo>`. Nunca sobrescreva uma versão anterior.
4. **Conferência:** `npx tsc --noEmit`, depois `npm run render -- <id> --frames` → abra `out/<id>_sheet.png` (e PNGs individuais em `out/<id>_frames/` quando precisar de detalhe). Corrija e repita (2–3 passadas) até tudo passar:
   - história legível: no frame 50 algo flui, no 75 o resultado está crescendo, no 149 a consequência aparece;
   - nada cortado nas bordas; o ator entra e sai por completo; sem sobreposição indesejada com o cenário;
   - camadas certas (o fluxo entra no recipiente, o conteúdo fica dentro dele);
   - o estilo é reconhecível num único frame; bom contraste;
   - textos (só nos estilos 51, 52, 64, 70, 71, 84 e 85) curtos, corretos e dentro do quadro. A fonte pixel só tem A–Z ! . e espaço (sem acentos).
5. **Final:** `npm run render -- <id> --final` (2160×2700, crf 16, ~20 s). Confira com `ffprobe` e uma tira de frames do MP4 (`ffmpeg -vf "select='not(mod(n\,15))',scale=270:-1,tile=10x1"`), copie para `renders/<id>.mp4` e entregue o arquivo ao usuário. Ofereça outro estilo ("agora em papercut").

**Vídeo mais longo (10, 30, 60 s):** não estique a história de 5 s. Escreva `src/films/<ideia>-<N>s-story.ts` com a própria `storyAt(f)` e a tabela de beats no topo (gancho nos primeiros 3 s, uma virada, a construção, o resultado e um final que celebre), registre o filme com `durationInFrames` (30 s = 900) e confira com `npm run render -- <id> --frames --at 60,140,180,300,500,625,740,800,890` (escolha um frame por beat). Exemplo pronto: `ideia-saude-30s-story.ts` + `ideia-saude-stick-figure.tsx`. O render final de 30 s leva alguns minutos: rode em background.

**Refazer em outro estilo:** mesma ideia, mesma tabela de beats e mesmo `-shapes.ts`, novo `src/films/<ideia>-<novo-estilo>.tsx`. Estilos 3D (57, 58, 59, 62, 80) usam meshes: veja `src/styles/3d/mesh.ts`.

## Regras de código e conteúdo
- Determinístico: sem `Math.random()` nem `Date`; use `hash()` de frame/índice. IDs de filter/clipPath únicos. Fontes só via `@remotion/google-fonts/<Font>`. Não instale nada além do `package.json`.
- Sem marcas, logos, pessoas reais, mapas reais, bandeiras, símbolos políticos, personagens ou obras existentes, nem fatos/estatísticas inventados.
- Os vídeos são mudos. Narração e trilha (ElevenLabs) entram depois, em outro passo, se pedidas.
- Licença do Remotion: grátis para pessoa física e empresas de até 3 pessoas.
