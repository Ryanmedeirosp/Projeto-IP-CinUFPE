# Registro de decisões do projeto

Este documento registra as principais decisões tomadas durante o desenvolvimento do AssaCIn's Creed, suas justificativas e sua situação atual.

O objetivo é manter um histórico simples e confiável das escolhas que definem as regras, a arquitetura e o funcionamento do jogo.

## Decisões do projeto

| Decisão | Justificativa | Situação |
|---|---|---|
| Reformular o projeto para o modelo AssaCIn's Creed: Odisseia Grega. | Adequar o jogo à proposta e à arquitetura definidas para a versão reformulada. | Adotada. |
| Desenvolver o jogo utilizando Python e Pygame. | Utilizar a linguagem e a biblioteca escolhidas para a implementação da aplicação 2D. | Adotada e implementada. |
| Utilizar Git e GitHub para versionamento e colaboração. | Permitir o desenvolvimento paralelo, registrar alterações e integrar contribuições por meio de pull requests. | Adotada e utilizada. |
| Organizar o código em módulos, com pastas específicas para assets, documentação, testes e ferramentas. | Separar responsabilidades, facilitar a manutenção e permitir o desenvolvimento paralelo. | Adotada na estrutura atual. |
| Configurar a duração da partida em 60 segundos. | Estabelecer um limite de tempo e permitir a definição do vencedor quando o cronômetro terminar. | Implementada em `settings.py`. |
| Ao término do tempo, comparar primeiro a vida dos jogadores e, em caso de empate, comparar as moedas. Se ambos os critérios forem iguais, iniciar a Morte Súbita. | Valorizar a sobrevivência durante a partida e utilizar as moedas como critério de desempate. | Implementada em `game.py` e integrada à aplicação. |
| Na Morte Súbita, reposicionar os jogadores com 1 ponto de vida, preservar moedas, armas e itens do cenário e suspender o cronômetro. A eliminação simultânea resulta em empate. | Resolver o empate sem descartar o progresso acumulado durante a partida. | Implementada em `game.py`. |
| Fora da Morte Súbita, se os dois jogadores forem eliminados simultaneamente, comparar suas moedas para determinar o vencedor; se forem iguais, declarar empate. | Definir um critério de desempate para eliminações simultâneas durante a partida normal. | Implementada em `game.py`. |

## Como registrar novas decisões

Adicionar uma nova entrada sempre que a equipe definir uma mudança relevante nas regras, na arquitetura, nos controles, nas dependências ou no fluxo de desenvolvimento.

Registrar somente decisões efetivamente discutidas ou adotadas pela equipe, sem preencher informações por suposição.

Modelo:

| Decisão | Justificativa | Situação |
|---|---|---|
| Descrever a decisão. | Explicar o motivo da escolha. | Pendente, adotada ou implementada. |