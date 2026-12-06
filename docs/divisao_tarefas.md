# Divisão de tarefas e acompanhamento das entregas

Este documento registra a **divisão de responsabilidades definida na apostila interna da equipe**. A divisão é uma referência de trabalho, não uma afirmação de que todos os itens já foram concluídos.

A tabela deve ser atualizada conforme cada integrante implementar, testar e integrar sua parte. Ao final do projeto, a coluna de situação deve refletir o que foi efetivamente entregue, e não apenas o que estava planejado.

## Responsabilidades por integrante

| Integrante | GitHub | Módulos principais | Escopo de responsabilidade | Situação / evidência |
|---|---|---|---|---|
| Daniel | `dsbl2` | `player.py`, `hud.py` | Movimento e estados do jogador; informações e interface exibidas no HUD. | Em andamento — atualizar após integração e revisão. |
| Ryan | `ryanmedeirosp` | `arena.py`, `graphics.py` | Mapa, geometria da arena, paredes, carregamento/cache de recursos gráficos e testes relacionados. | Em andamento — atualizar após integração e revisão. |
| Pedro Arthur | `pacszin` | `weapon.py`, `projectile.py` | Armas, projéteis, direção e cálculos de ataque/colisão associados. | Em andamento — módulos ainda não aparecem no ZIP de referência; registrar quando forem adicionados. |
| Davi | `dcf-dev` | `collectible.py`, `settings.py` | Geração e seleção de coletáveis, contadores, parâmetros e balanceamento. | Em andamento — atualizar após integração e revisão. |
| Thiago | `Sttoch` | `menu.py`, `audio.py` | Interface externa, eventos dos menus, configurações de áudio e reprodução de sons. | Em andamento — atualizar após integração e revisão. |
| Lucas Rangel | `lucasnobre903` | `game.py`, `main.py` | Integração dos sistemas, estados da aplicação, ciclo da partida, tempo e regras de encerramento. | Em andamento — ciclo básico e encerramento por tempo implementados; integração de combate pendente. |

> **Importante:** a apostila também prevê apoio de Thiago a Lucas nas transições do `App` em `main.py`, por revisão ou programação em dupla, evitando alterações simultâneas no mesmo arquivo em branches diferentes.

## Trabalho complementar em `tools/generate_assets.py`

A apostila distribui o trabalho do script auxiliar por trechos:

| Responsável | Trecho previsto na apostila |
|---|---|
| Ryan | Linhas 1–57: dependências, geração da matriz e arte do mapa. |
| Daniel | Linhas 58–74 e 88–94: guerreiros e corações. |
| Davi | Linhas 75–87: sprites de itens. |
| Thiago | Linhas 95–142: áudio original, créditos e reprodução. |
| Pedro Arthur / Lucas | Revisão do asset da flecha / validação e documentação dos recursos. |

O script atualmente presente no repositório pode ter mudado em relação à versão estudada na apostila. Portanto, os intervalos de linhas acima são uma **referência histórica da divisão**, não uma descrição garantida da versão atual. Atualize esta seção se o script for reorganizado.

## Entregáveis comuns a todos

Cada integrante deve, conforme a apostila:

- Reconstruir e compreender pelo menos um método central de sua responsabilidade.
- Escrever e executar testes para sua parte.
- Registrar commits que representem seu trabalho real.
- Explicar as dependências e os contratos com os outros módulos.
- Revisar o trabalho de pelo menos um colega.
- Informar com transparência o uso de ferramentas de IA, de acordo com as regras da disciplina.

## Histórico de atualização

| Data | O que foi atualizado | Responsável pela atualização |
|---|---|---|
| 06/12/2026 | Estrutura reorganizada para refletir a divisão da apostila e incluir campos de acompanhamento. | Equipe |
| A preencher | Atualização após integração das armas, projéteis e combate. | A definir |
| A preencher | Revisão final das contribuições efetivamente entregues por cada integrante. | Equipe |

## Como manter este documento atualizado

Quando uma parte for concluída, substituir a situação genérica por uma descrição verificável, por exemplo:

- `Implementado`: código integrado na branch principal ou na branch acordada.
- `Testado`: testes automatizados ou demonstração manual executados; registrar quais.
- `Pendente`: ainda não implementado ou aguardando dependência.
- `Revisão necessária`: implementado, mas ainda precisa de revisão ou integração.

Não marcar uma tarefa como concluída apenas porque o arquivo foi criado. Registrar também o teste ou a evidência de integração.
