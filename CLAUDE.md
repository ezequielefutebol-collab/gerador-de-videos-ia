# gerador-de-videos-ia

Projeto de vídeos curtos verticais (Reels/TikTok/Shorts) feitos com HyperFrames, um por pasta em `videos/<slug>/`.

## Regras permanentes do usuário

- **Formato padrão:** a skill `video-bonecos` (bonecos no palco escuro, narrado), salvo se o usuário pedir outro estilo.
- **Gancho, retenção e comentários em todo vídeo:**
  - Abrir com uma **pergunta-gancho** que prenda a atenção (já escrita na tela no primeiro frame).
  - Segurar a atenção até o fim: laço aberto logo após o gancho, cena nova a cada 2-3 s, uma quebra de padrão no meio,
    a resposta/virada perto do fim.
  - Terminar com uma **pergunta para o público responder nos comentários**, no balão de comentário na tela.
  - Detalhes em `.claude/skills/video-bonecos/SKILL.md` ("Estrutura do roteiro").
- **Hashtags em toda entrega:** sempre que gerar um vídeo, envie junto as **5 melhores hashtags** para ele, sem esperar o
  usuário pedir. Também salve as hashtags em `videos/<slug>/HASHTAGS.md`.
  - Em português, sem acento (`#educacaofinanceira`), minúsculas, 5 no total.
  - Misture alcance: 1-2 amplas do tema (`#disciplina`), 2 de nicho que descrevem o conteúdo exato (`#juroscompostos`)
    e 1 de comunidade/intenção (`#mentalidadedecrescimento`).
  - Nada genérico de engajamento (`#fyp`, `#viral`, `#explore`), nada de marca ou @ de terceiros, nada sem relação com o vídeo.
- **Vídeos de referência** (`referencias/`) são de outro criador e ficam só locais: não commitar enquanto o repositório for público.
