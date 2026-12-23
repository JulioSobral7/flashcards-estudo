# IA > Overfitting e regularização

## O que são overfitting e underfitting?

**Ideia:** **Underfitting**: o modelo é simples demais e erra até no treino. **Overfitting**: o modelo decora o ruído do treino e erra em dados novos.

**Como funciona:**

O diagnóstico vem de comparar o erro de treino com o de validação. Os dois altos indicam underfitting; treino baixo e validação alta indicam overfitting.

Contra underfitting, aumente a capacidade ou melhore as variáveis. Contra overfitting, use mais dados, regularização, augmentation, parada antecipada ou um modelo menor.

**Para que serve:**

- diagnosticar pelas curvas de treino e validação
- ajustar a complexidade
- decidir se faltam dados

**Matemática:**

$$\text{lacuna de generalização} = E_{\text{val}} - E_{\text{treino}}$$

E: erro médio em cada conjunto.

**Exemplo numérico:**

Treino 2% e validação 25% de erro: overfitting. Treino 24% e validação 25%: underfitting, se o esperado for bem menor.

**Gráfico:**

![Polinômios de grau 1, 3 e 11 ajustados aos mesmos pontos.](../img/overfitting.png)

*Polinômios de grau 1, 3 e 11 ajustados aos mesmos pontos.*

**Atenção:** Mais dados ajudam no overfitting, mas quase não ajudam no underfitting.

Nível: básico
Fonte: https://d2l.ai/chapter_linear-regression/generalization.html

## O que é o equilíbrio entre viés e variância?

**Ideia:** **Viés** é o erro por suposições simples demais. **Variância** é o quanto o modelo muda quando muda a amostra de treino.

**Como funciona:**

Para a perda quadrática, o erro esperado em um ponto se divide em três partes: viés ao quadrado, variância e um ruído que nenhum modelo remove. Modelos simples tendem a ter muito viés; modelos flexíveis, muita variância.

**Para que serve:**

- escolher a complexidade
- entender ensembles
- interpretar curvas de aprendizado

**Matemática:**

$$E\left[(y - \hat{f}(x))^2\right] = \text{Viés}^2 + \text{Var} + \sigma^2$$

F̂: modelo treinado; σ²: variância do ruído.

$$\text{Viés} = E[\hat{f}(x)] - f(x)$$

F: função verdadeira; a esperança é sobre amostras de treino.

**Exemplo numérico:**

Com viés 2, variância 1 e ruído 0,5, o erro esperado é 4 + 1 + 0,5 = 5,5.

**Gráfico:**

![Curvas ilustrativas: o erro total é mínimo no meio.](../img/vies-variancia.png)

*Curvas ilustrativas: o erro total é mínimo no meio.*

**Atenção:** Redes muito grandes nem sempre seguem a curva clássica em U (fenômeno de double descent).

Nível: intermediário
Fonte: https://scikit-learn.org/stable/auto_examples/ensemble/plot_bias_variance.html

## Qual a diferença entre regularização L1 e L2?

**Ideia:** Ambas somam à perda um castigo por pesos grandes. **L1** tende a zerar pesos; **L2** os encolhe sem zerar.

**Como funciona:**

A força é controlada por λ. No gradiente, L1 empurra cada peso para zero com intensidade constante, por isso pesos pequenos chegam exatamente a zero. L2 empurra proporcionalmente ao tamanho do peso, e o empurrão enfraquece perto de zero.

**Para que serve:**

- L1 para selecionar variáveis
- L2 como padrão contra overfitting
- combinar as duas (Elastic Net)

**Matemática:**

$$L_{L1} = L + \lambda \sum_i |w_i|, \qquad L_{L2} = L + \lambda \sum_i w_i^2$$

W: pesos; λ: força da regularização.

$$\frac{\partial}{\partial w_i}\,\lambda |w_i| = \lambda\,\text{sinal}(w_i), \qquad \frac{\partial}{\partial w_i}\,\lambda w_i^2 = 2\lambda w_i$$

Contribuição de cada penalidade ao gradiente.

**Exemplo numérico:**

Com λ = 0,1 e w = 0,01: o empurrão da L1 é 0,1 e o da L2 é apenas 0,002.

**Gráfico:**

![As elipses são o erro; a região azul é o limite dos pesos. Os cantos do losango favorecem pesos zero.](../img/l1-l2.png)

*As elipses são o erro; a região azul é o limite dos pesos. Os cantos do losango favorecem pesos zero.*

**Atenção:** Normalize as variáveis antes, porque a penalidade depende da escala. Em geral o viés não é penalizado.

Nível: intermediário
Fonte: https://scikit-learn.org/stable/modules/linear_model.html

## O que é dropout?

**Ideia:** Durante o treino, cada neurônio é desligado com probabilidade p, sorteada a cada passo.

**Como funciona:**

A rede não pode contar com um neurônio específico e aprende representações redundantes. Na versão usual (**inverted dropout**), as saídas que sobram são divididas por 1 − p no treino, mantendo a média; assim a inferência usa a rede completa sem ajuste.

**Para que serve:**

- reduzir overfitting em redes densas
- complementar weight decay
- estimar incerteza

**Matemática:**

$$\tilde{a}_i = \frac{m_i \, a_i}{1 - p}, \qquad m_i \sim \text{Bernoulli}(1 - p)$$

A: ativação; m: máscara (0 ou 1); p: probabilidade de desligar.

**Exemplo numérico:**

Com p = 0,5 e ativação 3, o neurônio sai como 0 ou 6. A média continua 3.

**Gráfico:**

![Os neurônios cinza foram desligados neste passo.](../img/dropout.png)

*Os neurônios cinza foram desligados neste passo.*

**Atenção:** Na inferência o dropout fica desligado; no PyTorch, chame model.eval().

**Exemplo em código:**

```python
import torch.nn as nn
camada = nn.Sequential(
    nn.Linear(128, 64), nn.ReLU(), nn.Dropout(0.5))
```

Nível: intermediário
Fonte: https://d2l.ai/chapter_multilayer-perceptrons/dropout.html

## O que é early stopping?

**Ideia:** Parar o treino quando o erro de validação deixa de melhorar, guardando os pesos da melhor época.

**Como funciona:**

O erro de treino costuma continuar caindo, mas a validação passa a subir quando o modelo começa a memorizar. A **paciência** define quantas épocas sem melhora são toleradas, para não parar por uma oscilação.

**Para que serve:**

- evitar overfitting
- economizar computação
- dispensar um número fixo de épocas

**Matemática:**

$$t^{*} = \arg\min_t E_{\text{val}}(t)$$

T*: época escolhida; Eval: erro de validação.

**Exemplo numérico:**

Melhor validação na época 27 e paciência 5: o treino para na época 32 e restaura os pesos da 27.

**Gráfico:**

![A linha tracejada marca a melhor época de validação.](../img/early-stopping.png)

*A linha tracejada marca a melhor época de validação.*

**Atenção:** A validação usada para parar não serve como estimativa final de desempenho.

Nível: básico
Fonte: https://d2l.ai/chapter_hyperparameter-optimization/index.html

## O que é data augmentation?

**Ideia:** Cria variações dos exemplos de treino, como rotações e cortes em imagens, preservando o rótulo.

**Para que serve:**

- poucos dados
- tornar o modelo robusto
- visão e áudio

**Atenção:** A transformação não pode mudar a classe: virar um 6 pode virar um 9.

**Exemplo:**

```python
from torchvision import transforms as T
aumento = T.Compose([
    T.RandomHorizontalFlip(),
    T.RandomRotation(10)])
```

Nível: básico
Fonte: https://d2l.ai/chapter_computer-vision/image-augmentation.html

## Por que normalizar as variáveis de entrada?

**Ideia:** Variáveis em escalas parecidas deixam a otimização mais estável e evitam que uma delas domine as distâncias.

**Como funciona:**

Se uma variável vai de 0 a 1 e outra de 0 a 100000, a superfície de erro vira um vale alongado, e o gradiente descendente avança devagar ou oscila. Em k-means, kNN e SVM, a distância passa a ser quase só a da variável maior. A **padronização** deixa média 0 e desvio 1.

**Para que serve:**

- redes neurais
- k-means e kNN
- SVM

**Matemática:**

$$z = \frac{x - \mu}{\sigma}$$

Μ e σ: média e desvio padrão calculados só no treino.

$$x' = \frac{x - x_{\min}}{x_{\max} - x_{\min}}$$

Alternativa: escala min-max para o intervalo de 0 a 1.

**Exemplo numérico:**

Altura 180 cm, média 170 e desvio 5: z = 2, dois desvios acima da média.

**Gráfico:**

![Com escalas diferentes, um passo pequeno o bastante para uma direção quase não avança na outra.](../img/normalizacao.png)

*Com escalas diferentes, um passo pequeno o bastante para uma direção quase não avança na outra.*

**Atenção:** Árvores de decisão quase não são afetadas. Nunca calcule μ e σ usando o teste.

**Exemplo em código:**

```python
from sklearn.preprocessing import StandardScaler
esc = StandardScaler().fit(X_tr)
X_te = esc.transform(X_te)
```

Nível: básico
Fonte: https://scikit-learn.org/stable/modules/preprocessing.html

## Como métodos de ensemble reduzem o erro?

**Ideia:** Combinam vários modelos. Bagging treina em amostras diferentes e reduz variância; boosting corrige os erros em sequência e reduz viés.

**Para que serve:**

- Random Forest
- Gradient Boosting
- dados tabulares

**Atenção:** Modelos muito parecidos entre si ganham pouco ao serem combinados.

Nível: intermediário
Fonte: https://scikit-learn.org/stable/modules/ensemble.html
