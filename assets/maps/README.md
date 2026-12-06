# Mapas (`assets/maps/`)

Esta pasta contém os recursos do mapa da arena.

| Arquivo | Finalidade |
|---|---|
| `arena.txt` | Matriz textual da arena: `#` representa parede e `.` representa área livre. |
| `arena.png` | Imagem do mapa gerada pelo script `tools/generate_assets.py`. |

## Gerar novamente a imagem

Na raiz do projeto, com as dependências instaladas:

```bash
python tools/generate_assets.py
```

O script lê as dimensões e o tamanho das células de `settings.py`. A geração do PNG é uma etapa de preparação de recurso; não é necessária a cada execução do jogo se o arquivo já existir.

Se a matriz ou as dimensões forem alteradas, executar os testes de arena e conferir se o PNG continua correspondendo ao mapa.
