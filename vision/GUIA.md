# Guia The Vision (pedido pelo usuário em 2026-12-27)
Regras permanentes para criar vídeos. Leia antes de cada vídeo, junto com `REFERENCIAS_E_ROTEIRO.md`, que traz a análise das 10 referências.
**Objetivo:** uma pequena história cinematográfica que faça parar de rolar, assistir até o fim, refletir e querer compartilhar. Não é "um vídeo motivacional".

## 1. História
- Uma ideia por vídeo. O conceito abstrato (medo, ego, disciplina, desculpa) vira personagem ou objeto que se vê.
- Ordem: conflito claro, obstáculo que cresce, transformação, final satisfatório ou que surpreende e muda o sentido do começo.
- Gancho entre 0,5 e 3 s, com o conflito já no primeiro quadro. Sem introdução, logo ou pedido para seguir.
- Mudança visual clara a cada poucos segundos. Nada de frase genérica ou clichê.
- Tudo original: não copiar personagem, cena inteira, logo, marca d'água ou melodia. As referências servem só de nível técnico.
- Não inventar informação, nome de música ou de instrumento.

## 2. Imagem
- Minimalista e cinematográfica: cenário escuro, luz direcional, sombra, reflexo, partículas discretas, profundidade de campo.
- Close no momento emocional, plano aberto para dar escala.
- Cores com sentido: branco = clareza/disciplina, vermelho = conflito, azul = solidão, dourado = conquista, cinza = conformidade.
- Personagem próprio: corpo liso de cápsulas, cabeça redonda, dois olhos ovais acesos e uma luz dourada no peito que mostra a coragem.

## 3. Texto
Curto, forte e legível. Só a palavra-chave colorida. Nunca explicar o que a imagem já mostra. Dentro da área segura.

## 4. Som: 6 camadas
Ambiência, música, foley, transições, clímax e resolução. Cada som tem uma função na história.
- Padrão das referências: o grave some entre 40% e 55% do vídeo e volta inteiro no clímax. Silêncio curto antes da virada.
- Sem saturar, sem ficar no máximo o tempo todo, sem repetir efeito.
- O som usa os mesmos tempos da animação (contato do pé, impacto). Alvo: -14 LUFS, pico -1,5 dB, estéreo equilibrado.
- Narração só se a história precisar: voz masculina grave e natural, em português do Brasil.
- Gosto do usuário: trap escuro e épico. Não gosta de lenta, triste ou com eco.

## 5. Antes de produzir
Escrever a linha do tempo: início e fim de cada cena, cenário, ação, câmera, texto, narração, música, efeitos, transição e emoção.

## 6. Especificação
9:16, 2160x3840 desejado, 30 ou 60 fps, 25 a 65 s, MP4, som estéreo, sem marca d'água de terceiros, sem quadro quebrado.
Se a animação for feita menor e ampliada, dizer isso ao usuário.

## 7. Conferência obrigatória
Revisar o resultado inteiro (quadros de todas as cenas, cortes, textos, volume, sincronia), corrigir e contar com clareza o que não deu para fazer ou
conferir. O áudio é medido, não ouvido: dizer isso.

## 8. Como fazer (aprendido em "Medo")
- `medo.py`: cena 3D no Blender como módulo Python (`pip install bpy` em ambiente próprio; apt: libegl1 libgl1 libgl1-mesa-dri libegl-mesa0
  mesa-vulkan-drivers libxkbcommon0 libsm6). `som_medo.py`: as 6 camadas. `final_medo.py`: brilho, cor, textos e 4K.
- Sem placa de vídeo, 1080x1920 leva uns 7 s por quadro: 38 s de vídeo = mais de 2 h. Começar cedo e rodar em segundo plano com retomada, porque o
  Blender às vezes cai. Renderizar em passadas espalhadas para revisar o filme antes do fim.
- Fazer antes uma prévia pequena do filme todo. Ela mostrou corpo tapando a câmera e pose com sentido errado, que quadros soltos não mostraram.
- Sombras leves (`shadow_resolution_scale` .5) quase não mudam a imagem e economizam muito tempo.
- 3D é para vídeo especial. Nos 2 vídeos diários com bonecos palito, use as seções 1 a 5 e 7 com o `palito/engine.py`; medida e duração seguem a `ROTINA.md`.

## 9. Publicação
Os vídeos da The Vision vão primeiro para o usuário ver. Só publicar ou pôr na fila diária quando ele mandar.
- "Medo": publicação no Instagram autorizada pelo usuário em 2026-12-27, assim que ficar pronto e conferido (Reels e Stories, uma vez). Vale só para este vídeo. **Já publicado em 2026-12-27 às 15h40 (Brasília): https://www.instagram.com/reel/Dhdl89MRqM8/ e Story 18247101442320409. Não postar de novo.** Arquivos de ~40 MB passam de 60 s na publicação: o aviso de tempo esgotado não é falha; conferir o histórico depois de uns 4 min.

## Já feitos (não repetir ideia)
- Medo: cresce quando você recua, encolhe quando você avança, e no fim é uma criança igual a você. "Leva ele junto."

## Onde estão os vídeos de referência
Repositório privado `referencias-videos`, do mesmo dono, pasta `videos/`. Numa conversa nova, é preciso ligar esse repositório (`add_repo`). Nunca copiar os arquivos para cá, que é público.
