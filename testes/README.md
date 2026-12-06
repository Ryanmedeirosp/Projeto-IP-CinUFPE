# Testes (`testes/`)

Os testes automatizados usam `unittest` e ficam separados dos módulos do jogo.

## Arquivos presentes no pacote de referência

| Arquivo | Escopo |
|---|---|
| `test_arena.py` | Validações relacionadas à matriz, mapa e recursos da arena. |
| `test_game.py` | Testes isolados das regras de encerramento e decisão de vencedor. |

A divisão de responsabilidades da apostila incentiva cada integrante a escrever e executar testes para seu módulo. A tabela acima descreve os arquivos presentes no pacote, não atribui autoria individual de cada teste.

## Executar todos os testes

Na raiz do projeto:

```bash
python -m unittest discover -s testes
```

Registrar no README principal ou no histórico de desenvolvimento a quantidade e o resultado dos testes somente após executá-los na versão correspondente do código.
