# Canoas Açaí: propostas de marca

| Pasta | Ideia |
|---|---|
| `1-casco` | O nome verga como o casco de uma canoa carregada de açaí |
| `2-caroco` | Letras redondas cortadas por canoas vistas de cima; o ç é o símbolo |
| `3-goiva` | Letra talhada em bloco com açaizeiro de xilogravura |

Cada pasta traz `logo` e `simbolo` em SVG (vetor, sem fontes) e PNG de 2000 px de largura, nas versões
`clara`, `escura`, `mono-preta` e `mono-branca`, `com-fundo` e `transparente`.

Cores: roxo polpa `#501050`, roxo noite `#2C0A2E`, verde mata `#2F7A34`, verde broto `#8CC04B`, creme tapioca `#F7EBD3`.

`fonte/` contém o desenho das letras e símbolos. Para refazer os SVG: `pip install shapely numpy && python3 fonte/marca.py`.

## Logomarca final

`final/`: PNG 4096 x 4096 e SVG. Para refazer: `pip install shapely numpy fonttools brotli && python3 fonte/final.py`.
Letras baseadas na Fraunces Black Italic (SIL OFL, licença em `fonte/fraunces-OFL.txt`).

Versão realista: `final/canoas-acai-realista-4k.png` (`python3 fonte/realista.py`, requer pillow). A canoa é uma imagem gerada por IA; letras e círculo são vetor.

Versão ilustrada (semirrealista): `final/canoas-acai-ilustrada-4k.png` (`python3 fonte/ilustrada.py`). A canoa também é imagem gerada por IA.
