# Recursos externos (`assets/`)

Esta pasta reúne os recursos utilizados pelo jogo, como imagens, sprites, mapas, fontes e arquivos de áudio. O código Python fica nos módulos da raiz do projeto.

## Organização

| Pasta / arquivo | Conteúdo |
|---|---|
| `audio/` | Músicas e efeitos sonoros do jogo. |
| `fonts/` | Espaço reservado para fontes externas, caso sejam necessárias. |
| `images/` | Espaço destinado a imagens gerais adicionais. |
| `items/` | Sprites dos itens e coletáveis, como moeda, espada, arco e flecha. |
| `maps/` | Matriz textual e imagem correspondente ao mapa da arena. |
| `players/` | Sprites dos personagens dos jogadores. |
| `ui/` | Imagens utilizadas na interface, como indicadores de vida. |

## Utilização dos recursos

Os recursos gráficos são carregados pelos módulos do jogo conforme a necessidade de cada funcionalidade.

- `players/` reúne os sprites dos jogadores.
- `items/` reúne os sprites dos itens.
- `ui/` armazena elementos gráficos da interface.
- `images/` fica destinada a imagens gerais adicionais.

## Geração do mapa

O script `tools/generate_assets.py` gera a imagem `maps/arena.png` a partir da matriz textual `maps/arena.txt`.

A matriz representa as paredes e áreas livres da arena. A imagem gerada corresponde à representação visual desse mapa.

## Créditos e licenças

Os créditos e as informações sobre a origem dos recursos devem ser mantidos nos documentos específicos de cada recurso.

O arquivo `CREDITOS_PLAYER_HUD.md` registra informações relacionadas aos sprites dos jogadores e aos elementos da interface.

Não atribuir autoria ou licença sem confirmação da origem.