# testes/

Testes simples, escritos com `assert`, para conferir que as regras do jogo continuam certas depois de cada mudança. Eles não abrem a janela do jogo.

| Arquivo | O que testa | Dono |
|---|---|---|
| `test_combate.py` | A matriz de defesa de `aplicar_golpe` (bloqueio, aparada, imunidade, poção) | Pedro |
| `test_mapa.py` | O mapa e a função `validar_mapa` | Ryan |

Ambos têm só o cabeçalho por enquanto **(planejado)**.

## Como escrever um teste
- Uma função por caso, com nome que diz o que é testado (`test_golpe_sem_escudo_tira_vida`).
- Cada função monta a situação, chama a função testada e confere o resultado com `assert`.
- Se um caso falhar, o `assert` mostra qual foi e o programa para.

## Como rodar
Rodar a partir da raiz do projeto, para os `import` encontrarem as pastas `classes/` e `utils/`. O comando exato será anotado aqui quando os primeiros testes existirem.