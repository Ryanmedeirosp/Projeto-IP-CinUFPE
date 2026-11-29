# utils/

Funções auxiliares que **não pertencem a uma classe específica** e são usadas em vários lugares do jogo. Separá-las evita código repetido.

| Arquivo | Para que serve | Dono | Situação |
|---|---|---|---|
| `assets.py` | Carregar imagens, sons e fontes da pasta `assets/` (`carregar_imagem` devolve um quadrado magenta se o arquivo não existir) | Davi | código |
| `colisao.py` | Colisões: círculo-retângulo, círculo-círculo e linha livre | Ryan | cabeçalho |
| `combate.py` | `aplicar_golpe` e `ResultadoGolpe`: a matriz de defesa em um só lugar | Pedro | esqueleto |
| `geometria.py` | Ponto dentro de um arco e distância de ponto a segmento | Daniel | cabeçalho |

Regra: se uma função começar a precisar guardar estado (atributos), ela provavelmente deveria virar uma classe em `classes/`.