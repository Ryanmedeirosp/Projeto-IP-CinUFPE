# Divisão de tarefas e acompanhamento das entregas

Este documento registra a **divisão de responsabilidades definida na apostila interna da equipe** e acompanha a implementação, os testes e a integração das atividades de cada integrante.

A divisão apresentada é uma referência de trabalho, não uma afirmação de que todos os itens já foram concluídos. A situação de cada atividade deve refletir o que foi efetivamente implementado e integrado, considerando também as dependências entre os módulos.

> **Escopo deste acompanhamento:** as situações descritas abaixo consideram principalmente a branch `feat/game-app`. Alterações que já foram integradas à `main`, mas ainda não foram incorporadas a essa branch, são identificadas separadamente.

## Responsabilidades por integrante

| Integrante | GitHub | Módulos principais | Escopo de responsabilidade | Situação / evidência |
|---|---|---|---|---|
| Daniel Barros | `dsbl2` | `player.py`, `hud.py` | Movimentação e estados dos jogadores; informações, contadores e interface exibidos durante a partida. | **Concluído e integrado** — implementação dos jogadores e da HUD, incluindo vida, contadores, armas equipadas, recarga, sprites dos personagens e efeitos visuais de dano. Alterações integradas à `feat/game-app` pelo PR #20. |
| Ryan Medeiros | `ryanmedeirosp` | `arena.py`, `graphics.py` | Mapa, geometria da arena, paredes, posições livres, carregamento e cache de recursos gráficos. | **Concluído e integrado** — arena baseada em matriz de colisão, imagem do mapa, identificação de posições livres, verificações de linha livre e recursos gráficos com carregamento e cache. Testes relacionados em `testes/test_arena.py`. |
| Pedro Arthur | `pacszin` | `weapon.py`, `projectile.py` | Sistema de combate, armas, projéteis, direção dos ataques e verificações de colisão. | **Concluído e integrado** — sistema de combate com espada e arco, gerenciamento de ataques, projéteis e verificações de alcance, direção e colisão com obstáculos e adversários. |
| Davi Ferro | `dcf-dev` | `collectible.py`, `settings.py` | Geração e coleta de itens, contadores, parâmetros e balanceamento do jogo. | **Concluído e integrado** — geração periódica e posicionamento dos coletáveis, identificação e processamento das coletas, contadores e centralização dos parâmetros de configuração e balanceamento. |
| Tiago Leal | `Sttoch` | `menu.py`, `audio.py` | Menus, navegação entre telas, opções, créditos, configurações de áudio e reprodução de músicas e efeitos sonoros. | **Concluído e integrado** — menus principal e de pausa, navegação por teclado e mouse, opções de volume, créditos, tela de resultado, reprodução de músicas e efeitos sonoros. Alterações integradas à aplicação. |
| Lucas Rangel | `lucasnobre903` | `game.py`, `main.py` | Integração dos sistemas, estados da aplicação, ciclo da partida, temporizador e regras de encerramento. | **Concluído e validado** — integração dos sistemas, estados da aplicação, temporizador e regras de encerramento implementados. Os 27 testes automatizados passaram, e os principais cenários foram validados manualmente, incluindo as condições de empate e a Morte Súbita. Revisão final da documentação e organização do histórico de contribuições da equipe. |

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

## Histórico de contribuições na versão reformulada

A tabela abaixo reúne as principais entregas realizadas e integradas ao repositório na versão reformulada do jogo. O registro considera os Pull Requests incorporados ao projeto a partir de 02/12/2026.

| Data | Pull Request | Entrega registrada | Responsável |
|---|---|---|---|
| 02/12/2026 | [PR #8](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/8) | Remoção de arquivos, módulos e testes pertencentes à estrutura antiga do jogo, que se tornaram incompatíveis após a reformulação para a Odisseia Grega. | Ryan Medeiros |
| 02/12/2026 | [PR #8](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/8) | Implementação da arena com carregamento de imagem PNG, validação das dimensões e verificação de linha livre entre pontos (`clear_line`). | Ryan Medeiros |
| 02/12/2026 | [PR #8](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/8) | Criação de `tools/generate_assets.py` para gerar a imagem `assets/maps/arena.png` a partir da matriz textual da arena. | Ryan Medeiros |
| 02/12/2026 | [PR #8](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/8) | Criação de testes de aceitação para a arena e o carregamento de sprites em `testes/test_arena.py`. | Ryan Medeiros |
| 03/12/2026 | [PR #9](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/9) | Conversão de `settings.py` para dataclasses imutáveis e atualização dos módulos dependentes para utilizar a nova estrutura de configurações. Preparação dos parâmetros e recursos iniciais de áudio. | Tiago Leal |
| 03/12/2026 | [PR #10](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/10) | Implementação do menu principal e do menu de pausa, com opções para iniciar, pausar, continuar, reiniciar e sair da partida. | Davi Ferro |
| 05/12/2026 | [PR #11](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/11) | Aprimoramento da validação e do carregamento da arena, implementação de cache para renderização de textos e recursos gráficos, criação do gerenciador de áudio e estrutura inicial da tela de créditos. | Tiago Leal |
| 06/12/2026 | [PR #12](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/12) | Integração do cronômetro de 60 segundos ao ciclo da partida, encerramento por tempo e determinação do vencedor com base na quantidade de moedas, incluindo ajustes na HUD. | Lucas Rangel |
| 06/12/2026 | [PR #13](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/13) | Implementação e integração do fluxo de estados da aplicação, da tela de resultado e das opções de reiniciar a partida ou retornar ao menu. Correção da contagem do tempo, criação de testes automatizados e atualização da documentação. | Lucas Rangel |
| 06/12/2026 | [PR #14](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/14) | Implementação e expansão dos menus, incluindo opções de volume, créditos e tela de resultado. Integração da reprodução de músicas conforme o estado da aplicação e ajustes na HUD e no sistema de coletáveis. | Tiago Leal |
| 06/12/2026 | [PR #15](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/15) | Implementação do sistema de combate com espada e arco, incluindo projéteis de flecha, verificações de colisão, regras de eliminação e integração das informações de vida e usos das armas à HUD. | Pedro Arthur |
| 07/12/2026 | [PR #16](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/16) | Integração de efeitos sonoros às ações de combate, incluindo sons relacionados a dano, espada e arco. | Pedro Arthur |
| 07/12/2026 | [PR #17](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/17) | Atualização do README e da documentação do projeto, inclusão de capturas de tela das principais telas e funcionalidades e execução da suíte de testes automatizados, com 19 testes aprovados. | Lucas Rangel |
| 07/12/2026 | [PR #18](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/18) | Implementação do modo Morte Súbita, com alteração das condições de vida dos jogadores, suspensão do cronômetro e adaptação da HUD para o novo modo de jogo. | Davi Ferro |
| 07/12/2026 | [PR #19](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/19) | Criação de testes automatizados para verificar o funcionamento e a integração do modo Morte Súbita, incluindo a suspensão do cronômetro, a eliminação de jogadores e o encaminhamento do resultado. A suíte alcançou 22 testes aprovados. | Lucas Rangel |
| 07/12/2026 | [PR #20](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/20) | Implementação e integração dos sprites dos jogadores e da HUD, incluindo rotação dos personagens, exibição das armas, efeitos visuais de dano, corações, ícones dos coletáveis e indicadores de recarga e durabilidade das armas. | Daniel Barros |
| 07/12/2026 | [PR #21](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/21) | Integração dos sprites dos coletáveis, incluindo moeda, espada e arco, com implementação de efeito de flutuação dos itens durante a partida. | Pedro Arthur |
| 07/12/2026 | [PR #22](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/22) | Alteração do ícone da janela do jogo, utilizando um sprite dos personagens. | Pedro Arthur |
| 07/12/2026 | [PR #23](https://github.com/Ryanmedeirosp/Projeto-IP-CinUFPE/pull/23) | Implementação de uma pausa de dois segundos e de um aviso visual ao iniciar a Morte Súbita, preservando moedas, armas e coletáveis da partida e reposicionando os jogadores para o início do novo modo. | Davi Ferro |

## Como manter este documento atualizado

Quando uma parte for concluída, substituir a situação genérica por uma descrição verificável, por exemplo:

- `Implementado`: código desenvolvido e presente na branch de trabalho acordada.
- `Integrado`: alterações incorporadas à branch utilizada pela equipe, sem depender de uma branch separada.
- `Testado`: testes automatizados ou demonstração manual executados; registrar quais.
- `Pendente`: ainda não implementado ou aguardando uma dependência.
- `Revisão necessária`: implementado, mas ainda precisa de revisão, ajustes ou integração.

Não marcar uma tarefa como concluída apenas porque o arquivo foi criado ou porque existe uma implementação em outra branch. Registrar também a evidência de teste e o estado da integração.