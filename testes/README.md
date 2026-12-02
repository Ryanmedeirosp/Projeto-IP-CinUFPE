# testes/

Testes simples, escritos com `unittest`, para conferir que as regras do jogo continuam certas depois de cada mudança. Eles não abrem a janela do jogo (usam o driver de vídeo `dummy` do SDL).

| Arquivo | O que testa | Dono |
|---|---|---|
| `test_arena.py` | Matriz da arena, validação do PNG, `clear_line`, `free_position` e o cache de `load_sprite` | Ryan |

## Como escrever um teste
- Uma função por caso, com nome que diz o que é testado (`test_parede_bloqueia_linha`).
- Cada função monta a situação, chama a função testada e confere o resultado.

## Como rodar
A partir da raiz do projeto:

```
python -m unittest discover -s testes -t .
```
