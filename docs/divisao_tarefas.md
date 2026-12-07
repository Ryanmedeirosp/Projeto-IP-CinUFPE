# Divisão de tarefas e acompanhamento das entregas

Este documento registra a **divisão de responsabilidades definida na apostila interna da equipe** e acompanha a implementação, os testes e a integração das atividades de cada integrante.

A divisão apresentada é uma referência de trabalho, não uma afirmação de que todos os itens já foram concluídos. A situação de cada atividade deve refletir o que foi efetivamente implementado e integrado, considerando também as dependências entre os módulos.

> **Escopo deste acompanhamento:** as situações descritas abaixo consideram principalmente a branch `feat/game-app`. Alterações que já foram integradas à `main`, mas ainda não foram incorporadas a essa branch, são identificadas separadamente.

## Responsabilidades por integrante

| Integrante | GitHub | Módulos principais | Escopo de responsabilidade | Situação / evidência |
|---|---|---|---|---|
| Daniel Barros | `dsbl2` | `player.py`, `hud.py` | Movimentação e estados dos jogadores; informações, contadores e interface exibidos durante a partida. | Em andamento — os módulos estão presentes na branch, mas Daniel ainda indicou que faria ajustes. A revisão final deve considerar essas alterações. |
| Ryan Medeiros | `ryanmedeirosp` | `arena.py`, `graphics.py` | Mapa, geometria da arena, paredes, posições livres, carregamento e cache de recursos gráficos. | Implementado — a arena utiliza matriz de colisão e imagem própria. Os testes relacionados estão em `testes/test_arena.py`. |
| Pedro Arthur | `pacszin` | `weapon.py`, `projectile.py` | Sistema de combate, armas, projéteis, direção dos ataques e verificações de colisão. | Integrado — o combate foi incorporado à `feat/game-app` por meio do merge de `origin/main`. A implementação inclui ataques com espada e arco, projéteis e verificações de colisão. |
| Davi Ferro | `dcf-dev` | `collectible.py`, `settings.py` | Geração e coleta de itens, contadores, parâmetros e balanceamento do jogo. | Implementado — os módulos estão presentes na branch e contemplam geração periódica, coleta e configuração dos itens. |
| Tiago Leal | `Sttoch` | `menu.py`, `audio.py` | Menus, navegação entre telas, opções, créditos, configurações de áudio e reprodução de músicas e efeitos sonoros. | Integrado — menus e áudio estão presentes na aplicação. As melhorias de áudio incorporadas à main pelo PR #16 também foram sincronizadas com a feat/game-app. |
| Lucas Rangel | `lucasnobre903` | `game.py`, `main.py` | Integração dos sistemas, estados da aplicação, ciclo da partida, temporizador e regras de encerramento. | Em andamento — fluxo menu → partida → resultado → reiniciar/menu implementado e testado. A integração do combate também foi concluída. Os 11 testes automatizados passaram, e o funcionamento geral foi validado manualmente. A revisão final e a documentação permanecem em andamento. |

> **Integração entre integrantes:** a apostila também prevê apoio de Tiago a Lucas nas transições da classe `App`, em `main.py`, por meio de revisão ou programação em dupla. Para evitar conflitos, alterações simultâneas no mesmo arquivo devem ser coordenadas entre os integrantes. As implementações de combate e as melhorias de áudio, anteriormente desenvolvidas em branches separadas, já foram incorporadas à `feat/game-app` por meio do merge de `origin/main`.

## Trabalho complementar em `tools/generate_assets.py`

A apostila distribui o trabalho do script auxiliar por trechos:

| Responsável | Trecho previsto na apostila |
|---|---|
| Ryan | Linhas 1–57: dependências, geração da matriz e arte do mapa. |
| Daniel | Linhas 58–74 e 88–94: guerreiros e corações. |
| Davi | Linhas 75–87: sprites de itens. |
| Tiago | Linhas 95–142: áudio original, créditos e reprodução. |
| Pedro Arthur / Lucas | Revisão do recurso da flecha, validação e documentação dos recursos. |

O script atualmente presente no repositório gera a imagem da arena (`assets/maps/arena.png`) a partir da matriz textual (`assets/maps/arena.txt`). Portanto, os intervalos de linhas acima representam a **divisão histórica prevista na apostila**, não uma descrição garantida da versão atual do script.

A geração de sprites e de recursos de áudio deve ser documentada separadamente quando estiver efetivamente presente no código ou quando houver outro registro de implementação correspondente.

## Entregáveis comuns a todos

Cada integrante deve, conforme a apostila:

- Reconstruir e compreender pelo menos um método central de sua responsabilidade.
- Escrever e executar testes para sua parte.
- Registrar commits que representem seu trabalho real.
- Explicar as dependências e os contratos com os outros módulos.
- Revisar o trabalho de pelo menos um colega.
- Informar com transparência o uso de ferramentas de IA, de acordo com as regras da disciplina.

A existência de um arquivo não é, por si só, evidência de conclusão. A implementação deve ser avaliada considerando seu funcionamento, seus testes e sua integração com o restante do projeto.

## Histórico de atualização

| Data | O que foi atualizado | Responsável pela atualização |
|---|---|---|
| 06/12/2026 | Estrutura reorganizada para refletir a divisão da apostila e incluir campos de acompanhamento. | Equipe |
| 07/12/2026 | Situações revisadas conforme a `feat/game-app`, diferenciando o combate e as melhorias de áudio já integrados à `main` daqueles ainda pendentes de sincronização. | Equipe |
| 07/12/2026 | Combate e melhorias de áudio sincronizados com a `feat/game-app` após o merge de `origin/main`; testes automatizados e validação manual realizados. | Lucas Rangel |
| A preencher | Revisão final das contribuições efetivamente entregues por cada integrante. | Equipe |

## Como manter este documento atualizado

Quando uma parte for concluída, substituir a situação genérica por uma descrição verificável, por exemplo:

- `Implementado`: código desenvolvido e presente na branch de trabalho acordada.
- `Integrado`: alterações incorporadas à branch utilizada pela equipe, sem depender de uma branch separada.
- `Testado`: testes automatizados ou demonstração manual executados; registrar quais.
- `Pendente`: ainda não implementado ou aguardando uma dependência.
- `Revisão necessária`: implementado, mas ainda precisa de revisão, ajustes ou integração.

Não marcar uma tarefa como concluída apenas porque o arquivo foi criado ou porque existe uma implementação em outra branch. Registrar também a evidência de teste e o estado da integração.