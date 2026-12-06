# Recursos externos (`assets/`)

Esta pasta contém os arquivos externos utilizados pelo jogo. O código Python fica nos módulos da raiz do projeto.

| Pasta | Conteúdo atual / finalidade |
|---|---|
| `audio/` | Músicas e efeitos sonoros em WAV. |
| `fonts/` | Espaço reservado para fontes externas; não há arquivo de fonte no pacote de referência. |
| `images/` | Espaço reservado para sprites e imagens; o diretório contém apenas o README no pacote de referência. |
| `maps/` | Matriz textual `arena.txt` e imagem gerada `arena.png`. |

## Geração do mapa

O script `tools/generate_assets.py` gera `assets/maps/arena.png` a partir de `assets/maps/arena.txt`. A execução é opcional para jogar quando a imagem gerada já está presente.

Na versão de referência, o mapa textual usa `#` para paredes e `.` para áreas livres. As dimensões e o tamanho das células são configurados em `settings.py`.

## Créditos e licenças

Manter os créditos de qualquer recurso de terceiros. Para recursos produzidos pela equipe ou gerados por script, registrar a origem e os responsáveis de acordo com a contribuição real.
