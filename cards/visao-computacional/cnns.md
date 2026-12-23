# Visão computacional > CNNs

## Por que usar CNN em vez de rede densa em imagens?

**Ideia:** A convolução usa **conexões locais** e **pesos compartilhados**, o que reduz muito os parâmetros e aproveita a estrutura espacial.

**Como funciona:**

Numa camada densa, cada saída se liga a todos os pixels e a vizinhança não significa nada. Numa convolução, um filtro pequeno percorre a imagem toda, então um padrão aprendido em um lugar é reconhecido em outro (equivariância à translação).

**Para que serve:**

- classificação
- detecção
- segmentação

**Matemática:**

$$P_{\text{conv}} = (k_h \cdot k_w \cdot C_{in} + 1)\cdot C_{out}$$

K: tamanho do filtro; C: canais de entrada e saída; o 1 é o viés.

$$P_{\text{densa}} = (n_{in} + 1)\cdot n_{out}$$

N: número de entradas e de saídas.

**Exemplo numérico:**

Numa entrada 224x224x3, 64 filtros 3x3 têm 1.792 parâmetros; uma camada densa com 100 saídas tem 15.052.900.

**Atenção:** Equivariância não é invariância: pooling e augmentation ajudam na segunda.

Nível: básico
Fonte: https://d2l.ai/chapter_convolutional-neural-networks/why-conv.html

## O que são stride e padding?

**Ideia:** **Stride** é de quantos pixels o filtro anda. **Padding** é a borda acrescentada em volta da entrada.

**Como funciona:**

Sem padding, cada convolução encolhe a imagem e usa menos as bordas. Com filtro k ímpar, stride 1 e padding (k − 1)/2, o tamanho se mantém. Stride 2 reduz aproximadamente pela metade.

**Para que serve:**

- preservar dimensões
- reduzir resolução
- calcular formas de camadas

**Matemática:**

$$o = \left\lfloor \frac{n + 2p - k}{s} \right\rfloor + 1$$

N: tamanho da entrada; p: padding; k: kernel; s: stride; o: saída.

**Exemplo numérico:**

n = 224, k = 7, p = 3 e s = 2: o = ⌊223/2⌋ + 1 = 112.

**Gráfico:**

![Entrada 5x5 com padding 1 (cinza) e filtro 3x3; vermelho e verde são posições seguidas.](../img/stride-padding.png)

*Entrada 5x5 com padding 1 (cinza) e filtro 3x3; vermelho e verde são posições seguidas.*

**Atenção:** Aplique a fórmula separadamente na altura e na largura.

**Exemplo em código:**

```python
import torch.nn as nn
conv = nn.Conv2d(3, 16, kernel_size=3, stride=1, padding=1)
```

Nível: intermediário
Fonte: https://d2l.ai/chapter_convolutional-neural-networks/padding-and-strides.html

## Para que serve o pooling?

**Ideia:** Reduz a resolução dos mapas de características **resumindo** cada região em um valor.

**Como funciona:**

O max pooling guarda a ativação mais forte, indicando que o padrão apareceu ali; o average pooling guarda a média. A redução economiza cálculo e tolera pequenos deslocamentos. O global average pooling reduz cada mapa a um único número antes da classificação.

**Para que serve:**

- diminuir o custo
- tolerar pequenos deslocamentos
- ampliar o campo receptivo

**Matemática:**

$$y_{i,j} = \max_{0 \le a,b < k} x_{si+a,\; sj+b}$$

K: tamanho da janela; s: stride.

**Exemplo numérico:**

O bloco (1, 3, 5, 2) vira 5 no max pooling e 2,75 no average pooling.

**Gráfico:**

![Cada bloco 2x2 vira o seu maior valor.](../img/pooling.png)

*Cada bloco 2x2 vira o seu maior valor.*

**Atenção:** O pooling não tem pesos para aprender e descarta a posição exata.

**Exemplo em código:**

```python
pool = nn.MaxPool2d(kernel_size=2, stride=2)
```

Nível: básico
Fonte: https://d2l.ai/chapter_convolutional-neural-networks/pooling.html

## O que é o campo receptivo?

**Ideia:** É a região da **entrada** que pode influenciar um determinado valor de uma camada.

**Como funciona:**

Cresce a cada camada com filtro maior que 1, e mais rápido depois de um stride maior que 1 ou pooling. Se o campo receptivo for menor que o objeto, a rede não o enxerga por inteiro. Na prática, o centro da região pesa mais que as bordas.

**Para que serve:**

- avaliar se a rede enxerga o objeto inteiro
- escolher kernels
- entender convoluções dilatadas

**Matemática:**

$$r_l = r_{l-1} + (k_l - 1)\prod_{i=1}^{l-1} s_i, \qquad r_0 = 1$$

R: campo receptivo; k: kernel; s: stride.

**Exemplo numérico:**

Duas 3x3 com stride 1: r = 5, com 18 pesos por canal, contra 25 de um filtro 5x5.

**Gráfico:**

![Um valor após duas convoluções de tamanho 3 depende de 5 entradas (corte em 1D).](../img/campo-receptivo.png)

*Um valor após duas convoluções de tamanho 3 depende de 5 entradas (corte em 1D).*

**Atenção:** Convoluções dilatadas ampliam o campo sem reduzir a resolução.

Nível: intermediário
Fonte: https://d2l.ai/chapter_convolutional-neural-networks/padding-and-strides.html

## O que são conexões residuais (ResNet)?

**Ideia:** A saída do bloco é a **entrada somada** ao que as camadas calculam, então o bloco aprende apenas a correção.

**Como funciona:**

Redes muito profundas sem atalhos chegavam a ter erro de treino maior que redes rasas. Com o atalho, aprender a identidade é fácil (basta F tender a zero), e o gradiente tem um caminho direto até as primeiras camadas.

**Para que serve:**

- treinar redes muito profundas
- backbones de visão
- também usadas em Transformers

**Matemática:**

$$y = F(x) + x$$

X: entrada do bloco; F: camadas do bloco.

$$\frac{\partial y}{\partial x} = \frac{\partial F}{\partial x} + I$$

I: identidade, a parcela que preserva o gradiente.

**Exemplo numérico:**

Se a derivada de F é 0,01, o fator sem atalho é 0,01; com atalho é 1,01.

**Gráfico:**

![Ilustração: sem atalho o sinal se atenua; o atalho mantém um caminho direto.](../img/resnet.png)

*Ilustração: sem atalho o sinal se atenua; o atalho mantém um caminho direto.*

**Atenção:** Quando as dimensões mudam, o atalho usa uma convolução 1x1.

Nível: intermediário
Fonte: https://d2l.ai/chapter_convolutional-modern/resnet.html
