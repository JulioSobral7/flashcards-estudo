# IA > Redes neurais e backpropagation

## O que faz um neurônio artificial?

**Ideia:** Calcula uma **soma ponderada** das entradas mais um viés e passa o resultado por uma **função de ativação**.

**Como funciona:**

Os pesos dizem quanto cada entrada importa e em que sentido; o viés desloca o ponto em que o neurônio responde. Com ativação sigmoide, um único neurônio é uma regressão logística. Muitas unidades em camadas conseguem aproximar funções bem mais complexas.

**Para que serve:**

- bloco básico das redes
- entender pesos
- relacionar com regressão logística

**Matemática:**

$$z = \sum_i w_i x_i + b, \qquad a = \sigma(z)$$

X: entradas; w: pesos; b: viés; σ: ativação.

**Exemplo numérico:**

Com x = (2, 1), w = (0,5, −1) e b = 0,5: z = 1 − 1 + 0,5 = 0,5 e a sigmoide dá a ≈ 0,62.

**Gráfico:**

![Exemplo numérico de um neurônio com duas entradas.](../img/neuronio.png)

*Exemplo numérico de um neurônio com duas entradas.*

**Atenção:** A analogia com o neurônio biológico é apenas uma inspiração.

Nível: básico
Fonte: https://d2l.ai/chapter_multilayer-perceptrons/mlp.html

## Para que servem as funções de ativação?

**Ideia:** Introduzem **não linearidade**. Sem elas, várias camadas equivalem a uma única transformação linear.

**Como funciona:**

Sigmoide leva ao intervalo (0, 1) e é usada em saídas binárias. Tanh vai de −1 a 1 e é centrada em zero. ReLU é o padrão simples nas camadas ocultas: barata e com gradiente 1 para entradas positivas. Onde sigmoide e tanh saturam, o gradiente fica quase zero.

**Para que serve:**

- ReLU nas camadas ocultas
- sigmoide em saída binária
- softmax em várias classes

**Matemática:**

$$\sigma(z) = \frac{1}{1+e^{-z}}, \qquad \tanh(z) = \frac{e^{z}-e^{-z}}{e^{z}+e^{-z}}, \qquad \text{ReLU}(z) = \max(0, z)$$

Z: soma ponderada do neurônio.

$$\sigma'(z) = \sigma(z)\,(1 - \sigma(z)) \le 0{,}25$$

Derivada da sigmoide.

**Exemplo numérico:**

W2(W1x) = (W2W1)x: duas camadas sem ativação são uma só matriz.

**Gráfico:**

![Sigmoide e tanh saturam nos extremos; ReLU não satura para valores positivos.](../img/ativacoes.png)

*Sigmoide e tanh saturam nos extremos; ReLU não satura para valores positivos.*

**Atenção:** ReLU pode gerar neurônios “mortos”, sempre em zero; Leaky ReLU e GELU são alternativas.

Nível: básico
Fonte: https://d2l.ai/chapter_multilayer-perceptrons/mlp.html

## O que faz a função softmax?

**Ideia:** Transforma um vetor de valores quaisquer (**logits**) em uma distribuição de probabilidade.

**Como funciona:**

A exponencial torna tudo positivo e amplia as diferenças; a divisão pela soma faz o total ser 1. Somar a mesma constante a todos os logits não muda o resultado, o que permite subtrair o maior para evitar estouro numérico. Uma **temperatura** T controla quão concentrada fica a distribuição.

**Para que serve:**

- saída de classificadores
- escolha do próximo token
- pesos de atenção

**Matemática:**

$$p_i = \frac{e^{z_i / T}}{\sum_j e^{z_j / T}}$$

Z: logits; p: probabilidades; T: temperatura (1 no caso padrão).

**Exemplo numérico:**

Para z = (2, 1, 0,1): exponenciais 7,39, 2,72 e 1,11, soma 11,21, probabilidades 0,66, 0,24 e 0,10.

**Gráfico:**

![Os logits viram probabilidades que somam 1, preservando a ordem.](../img/softmax.png)

*Os logits viram probabilidades que somam 1, preservando a ordem.*

**Atenção:** Probabilidade alta não garante que o modelo esteja bem calibrado.

**Exemplo em código:**

```python
import numpy as np
z = np.array([2.0, 1.0, 0.1])
p = np.exp(z - z.max()); p /= p.sum()
```

Nível: intermediário
Fonte: https://d2l.ai/chapter_linear-classification/softmax-regression.html

## Como funciona o gradiente descendente?

**Ideia:** Ajusta os pesos repetidamente no sentido **oposto ao gradiente**, a direção em que a perda mais cresce.

**Como funciona:**

A cada iteração calcula-se o gradiente e anda-se um passo proporcional à taxa de aprendizado η. Usando um mini-lote por vez (SGD), cada passo é barato e um pouco ruidoso. Em redes neurais a superfície não é convexa, e o resultado é um bom ponto, sem garantia de ser o ótimo global.

**Para que serve:**

- treinar redes
- regressões
- otimizar funções diferenciáveis

**Matemática:**

$$w_{t+1} = w_t - \eta \, \nabla L(w_t)$$

W: pesos; η: taxa de aprendizado; ∇L: gradiente da perda.

**Exemplo numérico:**

Para L(w) = w², o gradiente é 2w. Com w = 4 e η = 0,1: 4 → 3,2 → 2,56.

**Gráfico:**

![Passo pequeno demora, bom converge e grande demais diverge.](../img/gradiente.png)

*Passo pequeno demora, bom converge e grande demais diverge.*

**Atenção:** Nesse exemplo, η maior que 1 faz o peso se afastar cada vez mais.

Nível: básico
Fonte: https://d2l.ai/chapter_optimization/gd.html

## O que é backpropagation?

**Ideia:** É o algoritmo que calcula o gradiente da perda em relação a **todos** os pesos aplicando a regra da cadeia da saída para a entrada.

**Como funciona:**

Primeiro o **passo direto** calcula e guarda as ativações. Depois o **passo reverso** multiplica as derivadas locais, reaproveitando o que já foi calculado nas camadas seguintes. Por isso o custo é da mesma ordem de um passo direto, e não de um cálculo separado por peso.

**Para que serve:**

- treinar redes profundas
- entender autograd
- diagnosticar problemas de gradiente

**Matemática:**

$$\frac{\partial L}{\partial w} = \frac{\partial L}{\partial a} \cdot \frac{\partial a}{\partial z} \cdot \frac{\partial z}{\partial w}$$

Z: soma ponderada; a: ativação; L: perda.

$$\delta^{(l)} = \left((W^{(l+1)})^\top \delta^{(l+1)}\right) \odot \sigma'(z^{(l)})$$

Δ: erro da camada l; ⊙: produto elemento a elemento.

**Exemplo numérico:**

x = 2, w = 0,5, alvo 1, sigmoide e L = ½(a − 1)². Temos z = 1, a = 0,731 e gradiente (−0,269) · 0,197 · 2 = −0,106. Com η = 1, w passa a 0,606.

**Gráfico:**

![Um passo direto e o caminho de volta em uma rede de um neurônio.](../img/backprop.png)

*Um passo direto e o caminho de volta em uma rede de um neurônio.*

**Atenção:** Backpropagation calcula o gradiente; quem atualiza os pesos é o otimizador.

**Exemplo em código:**

```python
import torch
w = torch.tensor(2.0, requires_grad=True)
(w ** 2).backward()
print(w.grad)  # tensor(4.)
```

Nível: intermediário
Fonte: https://d2l.ai/chapter_multilayer-perceptrons/backprop.html

## Qual a diferença entre época, lote (batch) e iteração?

**Ideia:** Lote é o grupo de amostras usado em uma atualização. Iteração é uma atualização. Época é uma passagem por todo o treino.

**Para que serve:**

- configurar o treino
- estimar tempo
- ajustar o uso de memória

**Atenção:** Com 1000 amostras e lote de 100, uma época tem 10 iterações.

Nível: básico
Fonte: https://d2l.ai/chapter_optimization/minibatch-sgd.html

## O que são gradientes que desaparecem ou explodem?

**Ideia:** Como o gradiente é um **produto** de muitos fatores, em redes profundas ele pode tender a zero ou crescer sem controle.

**Como funciona:**

Se os fatores são menores que 1 (como a derivada da sigmoide, no máximo 0,25), as primeiras camadas quase não aprendem. Se são maiores que 1, os passos ficam enormes e a perda pode virar NaN. Os remédios são ReLU, inicialização adequada (Xavier ou He), normalização, conexões residuais e, contra explosão, recorte de gradiente.

**Para que serve:**

- usar ReLU e boa inicialização
- conexões residuais
- recorte de gradiente

**Matemática:**

$$\frac{\partial L}{\partial h_1} = \frac{\partial L}{\partial h_n} \prod_{k=2}^{n} \frac{\partial h_k}{\partial h_{k-1}}$$

H: saída de cada camada.

**Exemplo numérico:**

0,25 elevado a 10 é cerca de 0,00000095; 1,5 elevado a 20 é cerca de 3300.

**Gráfico:**

![Escala logarítmica: o produto de muitos fatores cai ou cresce exponencialmente.](../img/gradiente-some.png)

*Escala logarítmica: o produto de muitos fatores cai ou cresce exponencialmente.*

**Atenção:** Redes recorrentes em sequências longas sofrem muito com isso.

Nível: intermediário
Fonte: https://d2l.ai/chapter_multilayer-perceptrons/numerical-stability-and-init.html

## Para que serve a normalização em lote (batch normalization)?

**Ideia:** Padroniza as ativações usando a média e a variância do **mini-lote** e depois aplica uma escala e um deslocamento aprendidos.

**Como funciona:**

Isso estabiliza o treino e permite taxas de aprendizado maiores. Os parâmetros γ e β deixam a rede recuperar a escala que for útil. Na inferência usam-se médias acumuladas durante o treino, pois não se quer depender do lote.

**Para que serve:**

- redes convolucionais
- permitir taxas maiores
- reduzir a sensibilidade à inicialização

**Matemática:**

$$\hat{x}_i = \frac{x_i - \mu_B}{\sqrt{\sigma_B^2 + \epsilon}}, \qquad y_i = \gamma \hat{x}_i + \beta$$

ΜB e σB²: média e variância do lote; ε: evita divisão por zero.

**Exemplo numérico:**

Lote (2, 4, 6): média 4 e desvio ≈ 1,63, resultado ≈ (−1,22, 0, 1,22).

**Gráfico:**

![A distribuição passa a ter média 0 e desvio 1, antes do ajuste por γ e β.](../img/batchnorm.png)

*A distribuição passa a ter média 0 e desvio 1, antes do ajuste por γ e β.*

**Atenção:** Lotes muito pequenos dão estatísticas ruins; Layer Norm, usada em Transformers, não depende do lote.

Nível: avançado
Fonte: https://d2l.ai/chapter_convolutional-modern/batch-norm.html

## Qual a diferença entre SGD e Adam?

**Ideia:** **SGD** usa o mesmo passo para todos os pesos. **Adam** adapta o passo de cada peso pelo histórico dos seus gradientes.

**Como funciona:**

O Adam mantém duas médias móveis: a do gradiente (direção, como o momentum) e a do gradiente ao quadrado (escala). Dividir uma pela raiz da outra reduz o passo onde os gradientes são grandes e o aumenta onde são pequenos. A correção de viés compensa o início em zero.

**Para que serve:**

- Adam como ponto de partida
- SGD com momentum em visão
- comparar na validação

**Matemática:**

$$m_t = \beta_1 m_{t-1} + (1-\beta_1) g_t, \qquad v_t = \beta_2 v_{t-1} + (1-\beta_2) g_t^2$$

G: gradiente; valores usuais β1 = 0,9 e β2 = 0,999.

$$w_{t+1} = w_t - \eta \frac{\hat{m}_t}{\sqrt{\hat{v}_t} + \epsilon}, \qquad \hat{m}_t = \frac{m_t}{1-\beta_1^t}, \quad \hat{v}_t = \frac{v_t}{1-\beta_2^t}$$

Versões corrigidas das duas médias.

**Exemplo numérico:**

No primeiro passo, m̂ = g e v̂ = g², então o ajuste tem tamanho próximo de η, seja o gradiente 0,01 ou 100.

**Gráfico:**

![Trajetórias em um vale alongado, com a mesma taxa de aprendizado.](../img/sgd-adam.png)

*Trajetórias em um vale alongado, com a mesma taxa de aprendizado.*

**Atenção:** Adam costuma convergir rápido, mas nem sempre generaliza melhor. AdamW trata o weight decay separadamente.

**Exemplo em código:**

```python
import torch
opt = torch.optim.Adam(modelo.parameters(), lr=1e-3)
```

Nível: intermediário
Fonte: https://d2l.ai/chapter_optimization/adam.html
