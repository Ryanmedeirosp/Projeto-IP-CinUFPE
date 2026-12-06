# Fluxo de trabalho com Git

O Git e o GitHub são usados para manter o histórico do projeto e permitir o trabalho paralelo da equipe.

## Regras gerais

- `main` deve receber alterações integradas e revisadas; evitar commits diretos nela.
- Trabalhar em branches específicas para cada funcionalidade ou correção.
- Antes de abrir um pull request, atualizar a branch com as alterações relevantes da base e resolver conflitos com cuidado.
- Solicitar revisão de outro integrante.
- Não alterar simultaneamente o mesmo arquivo em branches diferentes sem combinar previamente com a pessoa responsável.
- Não usar operações destrutivas (`reset --hard`, force push ou descarte de alterações) sem autorização e compreensão do impacto.

## Fluxo recomendado

1. Atualizar a branch-base acordada pela equipe.
2. Criar ou mudar para a branch da tarefa.
3. Implementar uma alteração pequena e coerente.
4. Executar os testes relevantes.
5. Conferir `git status` e revisar o diff.
6. Fazer commit com mensagem clara.
7. Enviar a branch ao GitHub.
8. Abrir pull request para a branch-base definida pela equipe.
9. Pedir revisão e só então realizar o merge.

> A branch-base e o destino do pull request devem seguir o acordo atual da equipe. Não presumir que toda tarefa deve ser aberta diretamente para `main` se o grupo estiver usando uma branch de integração.

## Padrão de nomes e commits

Exemplos de prefixos:

| Prefixo | Uso | Exemplo |
|---|---|---|
| `feat` | Nova funcionalidade | `feat: integra projéteis` |
| `fix` | Correção de comportamento | `fix: corrige contagem do tempo` |
| `docs` | Documentação | `docs: atualiza divisão de tarefas` |
| `refactor` | Reorganização sem mudar o comportamento | `refactor: separa lógica da arena` |
| `test` | Inclusão ou ajuste de testes | `test: adiciona casos de empate` |
| `chore` | Configuração e manutenção | `chore: atualiza dependências` |

## Convenções de código

- Arquivos e funções: `snake_case`.
- Classes: `PascalCase`.
- Constantes: nomes em maiúsculas.
- Evitar espaços e acentos em nomes de arquivos.

## Registro de exceções ao fluxo

Se a equipe adotar uma branch de integração, um fluxo diferente de revisão ou uma convenção específica para a entrega, registrar aqui a decisão e a data.
