# IA > Como os modelos aprendem

## Como o perceptron aprende?

**Ideia:** Ajusta os pesos **só quando erra**, na direção que corrige o erro.

**Como funciona:**

A saída é um limiar sobre a soma ponderada. Se as classes são separáveis por uma reta, o algoritmo converge. A regra LMS, de Widrow e Hoff, é parecida, mas proporcional ao erro contínuo.

**Para que serve:**

- entender a origem das redes
- classificadores lineares
- aprendizado online

**Matemática:**

$$w \leftarrow w + \eta\,(y - \hat{y})\,x$$

Y: rótulo; ŷ: previsão (0 ou 1); η: passo.

**Exemplo numérico:**

w = (0, 0), x = (1, 2), y = 1 e ŷ = 0, η = 1: novo w = (1, 2).

**Gráfico:**

![Reta separadora aprendida.](../img/perceptron.png)

*Reta separadora aprendida.*

**Atenção:** Não resolve XOR; é preciso mais de uma camada.

Nível: básico
Fonte: The Welch Labs Illustrated Guide to AI, Stephen Welch, p. 34 do PDF

## Por que a AlexNet foi um marco?

**Ideia:** Em 2012 mostrou que uma **CNN profunda** treinada em GPUs superava de longe os métodos anteriores no ImageNet.

**Como funciona:**

Empilhou camadas convolucionais e densas, com ReLU, dropout e aumento de dados. As representações foram aprendidas, não desenhadas à mão.

**Para que serve:**

- contexto histórico
- entender a virada para escala
- visualizar filtros aprendidos

**Exemplo:**

A primeira camada aprende filtros de bordas e cores; as mais profundas, partes de objetos.

**Atenção:** O sucesso veio do conjunto: dados, GPUs e algoritmos.

Nível: básico
Fonte: The Welch Labs Illustrated Guide to AI, Stephen Welch, p. 191 do PDF

## O que são leis de escala de modelos de linguagem?

**Ideia:** Relações empíricas que preveem a **perda** pelo tamanho do modelo e dos dados.

**Como funciona:**

O erro se divide em uma parte que cai com mais parâmetros, outra que cai com mais dados e uma irredutível, ligada à entropia do texto. Elas orientam como gastar o orçamento de treino.

**Para que serve:**

- planejar treinos
- equilibrar parâmetros e dados
- extrapolar de modelos pequenos

**Matemática:**

$$L(N, D) = \frac{A}{N^{\alpha}} + \frac{B}{D^{\beta}} + E$$

N: parâmetros; D: tokens de treino; E: erro irredutível.

**Exemplo numérico:**

O livro cita um estudo em que, no conjunto usado, a perda não passaria abaixo de 1,69 mesmo com modelo e dados infinitos.

**Gráfico:**

![A perda se aproxima de um piso.](../img/escala.png)

*A perda se aproxima de um piso.*

**Atenção:** São ajustes empíricos, válidos no regime medido.

Nível: avançado
Fonte: The Welch Labs Illustrated Guide to AI, Stephen Welch, p. 225 do PDF

## O que é superposição em redes neurais?

**Ideia:** A rede representa **mais conceitos do que tem neurônios**, espalhando cada um por vários.

**Como funciona:**

Por isso um neurônio responde a coisas sem relação. **Sparse autoencoders** tentam separar as ativações em muitas direções, poucas ativas por vez, mais fáceis de interpretar.

**Para que serve:**

- interpretabilidade
- entender comportamentos
- intervir no modelo

**Matemática:**

$$L = \lVert x - \hat{x} \rVert^2 + \lambda \lVert h \rVert_1$$

X: ativações; x̂: reconstrução; h: código esparso; λ: peso da esparsidade.

**Exemplo numérico:**

Três conceitos em um plano de duas dimensões podem usar direções a 120° uma da outra, com alguma interferência.

**Gráfico:**

![Três direções em um espaço de duas dimensões.](../img/superposicao.png)

*Três direções em um espaço de duas dimensões.*

**Atenção:** As features encontradas dependem do autoencoder e não cobrem tudo.

Nível: avançado
Fonte: The Welch Labs Illustrated Guide to AI, Stephen Welch, p. 256 do PDF

## Como o CLIP relaciona imagens e texto?

**Ideia:** Treina um codificador de imagem e um de texto para um **espaço comum**.

**Como funciona:**

Em um lote, o par correto deve ter a maior similaridade e os demais a menor (aprendizado contrastivo). Depois classifica sem treino extra, comparando a imagem com descrições.

**Para que serve:**

- busca de imagens por texto
- classificação zero-shot
- guiar geradores

**Matemática:**

$$L_i = -\ln \frac{e^{s_{ii}/\tau}}{\sum_j e^{s_{ij}/\tau}}$$

S: similaridade do cosseno imagem-texto; τ: temperatura.

**Exemplo numérico:**

Em um lote de 256 pares, cada imagem tem 1 texto certo e 255 errados.

**Gráfico:**

![Matriz de similaridade: a diagonal são os pares corretos.](../img/clip.png)

*Matriz de similaridade: a diagonal são os pares corretos.*

**Atenção:** Herda vieses dos dados da web e é fraco em contagem.

Nível: avançado
Fonte: The Welch Labs Illustrated Guide to AI, Stephen Welch, p. 297 do PDF

## Como um modelo de difusão gera imagens?

**Ideia:** Aprende a **remover ruído** passo a passo, partindo de ruído puro.

**Como funciona:**

No treino soma-se ruído conhecido a imagens reais e a rede aprende a prevê-lo. Na geração aplica-se a rede repetidamente. Um texto, via CLIP ou similar, guia o processo.

**Para que serve:**

- texto para imagem
- preencher regiões
- áudio e vídeo

**Matemática:**

$$x_t = \sqrt{\bar{\alpha}_t}\,x_0 + \sqrt{1-\bar{\alpha}_t}\,\epsilon$$

X0: imagem; ε: ruído gaussiano; ᾱ: quanto do sinal resta no passo t.

$$L = \lVert \epsilon - \epsilon_\theta(x_t, t) \rVert^2$$

Εθ: ruído previsto pela rede.

**Exemplo numérico:**

Com ᾱ = 0,25, o sinal entra com peso 0,5 e o ruído com 0,87.

**Gráfico:**

![Uma imagem recebendo cada vez mais ruído.](../img/difusao.png)

*Uma imagem recebendo cada vez mais ruído.*

**Atenção:** A geração exige vários passos; métodos como DDIM reduzem o número.

Nível: avançado
Fonte: The Welch Labs Illustrated Guide to AI, Stephen Welch, p. 320 do PDF
