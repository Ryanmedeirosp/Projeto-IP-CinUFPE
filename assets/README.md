# assets/

Aqui ficam **todos os arquivos externos** do jogo (imagens, sons, músicas e fontes). Nenhum código Python entra nesta pasta.

Separar os arquivos do código permite trocar uma imagem ou um som sem mexer na lógica do jogo.

| Pasta | O que guardar |
|---|---|
| `images/` | Fundo, sprites dos personagens e das armas, coletáveis, ícones da interface |
| `sounds/` | Efeitos sonoros curtos (golpes, coleta, fim de rodada) |
| `music/` | Músicas de fundo (menu, partida, tela final) |
| `fonts/` | Fontes `.ttf`/`.otf` usadas na interface e nos menus |

## Como o jogo carrega os arquivos
- Os caminhos das pastas ficam definidos em `configuracao.py` (`PASTA_IMAGENS`, `PASTA_SONS`, `PASTA_MUSICAS`), nunca escritos direto no código.
- As imagens são carregadas por `carregar_imagem(nome)`, em `utils/assets.py`. Se o arquivo não existir, a função devolve um quadrado magenta e o jogo continua rodando sem a arte.

## Regras
- Nomes em minúsculo, sem espaços e sem acentos, em português (`coracao_vermelho.png`, não `Coração Vermelho.png`).
- Use apenas arquivos livres de direitos autorais ou criados pelo grupo. Anote a fonte e a licença de cada arquivo baixado no README da pasta correspondente.
- Sons, músicas e arte própria são extras: o jogo funciona sem eles (o requisito mínimo é o jogo com coletáveis e contador).