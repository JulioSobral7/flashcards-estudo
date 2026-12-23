# IA > Tipos de aprendizado

## Qual a diferença entre aprendizado supervisionado e não supervisionado?

**Ideia:** No supervisionado, o modelo aprende com exemplos que têm a resposta certa. No não supervisionado, busca estrutura em dados sem rótulos.

**Para que serve:**

- classificação e regressão (supervisionado)
- agrupamento e redução de dimensão (não supervisionado)
- escolher a abordagem pelo tipo de dado

**Atenção:** Rotular dados costuma ser a parte mais cara.

Nível: básico
Fonte: https://scikit-learn.org/stable/user_guide.html

## Qual a diferença entre classificação e regressão?

**Ideia:** **Regressão** prevê um número contínuo; **classificação** escolhe uma categoria entre um conjunto fixo.

**Como funciona:**

As duas aprendem uma função a partir de exemplos rotulados. O que muda é a saída e a forma de medir o erro. Na regressão, a perda mede a distância numérica até o valor correto. Na classificação, o modelo costuma produzir uma probabilidade por classe, e um limiar ou o maior valor define a resposta.

**Para que serve:**

- spam ou não spam
- preço de um imóvel
- escolher a função de perda e a métrica

**Matemática:**

$$\text{MSE} = \frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)^2$$

Perda usual em regressão; y é o valor real e ŷ o previsto.

$$P(y = 1 \mid x) = \frac{1}{1 + e^{-(w^\top x + b)}}$$

Regressão logística, um classificador binário; w são os pesos e b o viés.

**Exemplo numérico:**

Prever o preço de um imóvel (R$ 420 mil) é regressão. Dizer se ele será vendido em 30 dias (sim, com probabilidade 0,8) é classificação.

**Gráfico:**

![À esquerda, a reta estima um valor; à direita, a linha separa duas classes.](../img/regressao-classificacao.png)

*À esquerda, a reta estima um valor; à direita, a linha separa duas classes.*

**Atenção:** Apesar do nome, a regressão logística é usada para classificação.

Nível: básico
Fonte: https://scikit-learn.org/stable/supervised_learning.html

## O que é aprendizado por reforço?

**Ideia:** Um **agente** observa um estado, toma uma ação, recebe uma **recompensa** e aprende uma **política** que maximiza a recompensa acumulada.

**Como funciona:**

Diferente do aprendizado supervisionado, ninguém informa a ação correta: o agente só recebe um sinal de quão bom foi o resultado, às vezes muitos passos depois. Por isso o objetivo é o retorno, a soma das recompensas futuras descontadas por um fator γ entre 0 e 1.

Um método clássico, o Q-learning, mantém uma estimativa do valor de cada ação em cada estado e a corrige a cada experiência.

**Para que serve:**

- jogos
- robótica
- ajuste de modelos de linguagem com preferências humanas

**Matemática:**

$$G_t = \sum_{k=0}^{\infty} \gamma^k r_{t+k+1}$$

G: retorno; γ: fator de desconto; r: recompensa.

$$Q(s,a) \leftarrow Q(s,a) + \alpha\left[r + \gamma \max_{a'} Q(s',a') - Q(s,a)\right]$$

S: estado; a: ação; s': próximo estado; α: taxa de aprendizado.

**Exemplo numérico:**

Com γ = 0,9 e três recompensas iguais a 1: G = 1 + 0,9 + 0,81 = 2,71.

**Gráfico:**

![Quanto menor o γ, mais o agente ignora recompensas distantes.](../img/retorno-descontado.png)

*Quanto menor o γ, mais o agente ignora recompensas distantes.*

**Atenção:** É preciso equilibrar explorar ações novas e aproveitar as já conhecidas.

Nível: intermediário
Fonte: https://d2l.ai/chapter_reinforcement-learning/index.html

## O que é aprendizado auto-supervisionado?

**Ideia:** Os rótulos são criados a partir dos próprios dados, como prever uma palavra escondida ou a próxima palavra.

**Para que serve:**

- pré-treinar modelos de linguagem
- aprender representações de imagens
- aproveitar dados sem rótulo

**Atenção:** Depois costuma haver ajuste fino em uma tarefa específica.

Nível: intermediário
Fonte: https://d2l.ai/chapter_natural-language-processing-pretraining/bert.html

## O que é transfer learning (aprendizado por transferência)?

**Ideia:** Reaproveita um modelo treinado em uma tarefa grande como ponto de partida para outra, ajustando parte ou todos os pesos.

**Para que serve:**

- poucos dados disponíveis
- reduzir tempo de treino
- classificadores de imagem e de texto

**Atenção:** Funciona melhor quando as duas tarefas são parecidas.

Nível: intermediário
Fonte: https://d2l.ai/chapter_computer-vision/fine-tuning.html

## Como funciona o algoritmo k-means?

**Ideia:** Agrupa os dados em k grupos, cada um representado por um **centroide**, a média dos seus pontos.

**Como funciona:**

O algoritmo alterna dois passos até os grupos pararem de mudar: (1) atribuir cada ponto ao centroide mais próximo; (2) mover cada centroide para a média dos pontos atribuídos a ele.

Cada passo nunca aumenta a soma das distâncias ao quadrado, mas o resultado pode ser um mínimo local. Por isso ele é executado várias vezes com inicializações diferentes (k-means++ é o padrão comum).

**Para que serve:**

- segmentar clientes
- reduzir cores de uma imagem
- explorar dados sem rótulos

**Matemática:**

$$J = \sum_{j=1}^{k} \sum_{x \in C_j} \lVert x - \mu_j \rVert^2$$

J: inércia a minimizar; Cj: grupo j; μj: centroide do grupo.

**Exemplo numérico:**

Pontos 1, 2, 10 e 11, centros iniciais 1 e 2. Primeira rodada: grupos {1} e {2, 10, 11}, novos centros 1 e 7,67. Segunda: {1, 2} e {10, 11}, centros 1,5 e 10,5.

**Gráfico:**

![Os centros (X vermelho) saem de posições ruins e vão para o meio dos grupos.](../img/kmeans.png)

*Os centros (X vermelho) saem de posições ruins e vão para o meio dos grupos.*

**Atenção:** O resultado depende da inicialização e da escala das variáveis. Ele também assume grupos aproximadamente esféricos.

**Exemplo em código:**

```python
from sklearn.cluster import KMeans
grupos = KMeans(n_clusters=3, n_init=10).fit_predict(X)
```

Nível: intermediário
Fonte: https://scikit-learn.org/stable/modules/clustering.html#k-means

## Para que separar treino, validação e teste?

**Ideia:** O treino ajusta os pesos, a validação escolhe hiperparâmetros e o teste estima o desempenho final em dados nunca usados.

**Para que serve:**

- medir generalização
- comparar modelos
- detectar overfitting

**Atenção:** Ajustar o modelo olhando o teste torna a estimativa otimista.

**Exemplo:**

```python
from sklearn.model_selection import train_test_split
X_tr, X_te, y_tr, y_te = train_test_split(
    X, y, test_size=0.2, random_state=42)
```

Nível: básico
Fonte: https://scikit-learn.org/stable/modules/cross_validation.html
