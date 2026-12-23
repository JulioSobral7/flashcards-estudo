# IA > Métricas

## O que mostra uma matriz de confusão?

**Ideia:** É uma tabela que cruza a classe **real** com a classe **prevista**, mostrando quais tipos de acerto e erro o modelo comete.

**Como funciona:**

No caso binário há quatro células: verdadeiro positivo (VP), falso negativo (FN, o caso que escapou), falso positivo (FP, o alarme falso) e verdadeiro negativo (VN). Com várias classes, a matriz cresce, e os valores fora da diagonal mostram quais classes são confundidas entre si.

**Para que serve:**

- ver que tipo de erro ocorre
- calcular outras métricas
- comparar limiares

**Matemática:**

$$\text{acurácia} = \frac{VP + VN}{VP + VN + FP + FN}$$

A fração da diagonal principal.

**Exemplo numérico:**

Com VP = 40, FN = 20, FP = 10 e VN = 930: acurácia 0,97, precisão 40/50 = 0,80 e recall 40/60 = 0,67.

**Gráfico:**

![Exemplo com 1000 casos, 60 deles positivos.](../img/matriz-confusao.png)

*Exemplo com 1000 casos, 60 deles positivos.*

**Atenção:** Confira a convenção de linhas e colunas da biblioteca usada. No scikit-learn, linhas são o real, e com rótulos 0 e 1 a primeira célula é o VN.

**Exemplo em código:**

```python
from sklearn.metrics import confusion_matrix
print(confusion_matrix([0, 1, 1, 0], [0, 1, 0, 0]))
```

Nível: básico
Fonte: https://scikit-learn.org/stable/modules/model_evaluation.html#confusion-matrix

## Por que a acurácia pode enganar?

**Ideia:** A acurácia conta todos os acertos juntos. Quando uma classe é muito mais frequente, ela domina o número.

**Como funciona:**

Um modelo pode ignorar completamente a classe rara e ainda parecer excelente. Para enxergar isso, compare com um **baseline** (prever sempre a classe majoritária) e use métricas por classe, como recall, ou a acurácia balanceada, que é a média do recall de cada classe.

**Para que serve:**

- desconfiar de resultados em detecção de fraude
- escolher precisão e recall
- usar um baseline

**Matemática:**

$$\text{acurácia balanceada} = \frac{1}{2}\left(\frac{VP}{VP+FN} + \frac{VN}{VN+FP}\right)$$

Média entre o acerto nos positivos e o acerto nos negativos.

**Exemplo numérico:**

Em 1000 casos com 10 positivos, responder sempre “negativo” acerta 990 (99%), com recall 0 e acurácia balanceada 0,5.

**Gráfico:**

![O modelo inútil tem 99% de acurácia e não encontra nenhum positivo.](../img/acuracia-desbalanceada.png)

*O modelo inútil tem 99% de acurácia e não encontra nenhum positivo.*

**Atenção:** Um valor alto só significa algo quando comparado ao baseline.

Nível: básico
Fonte: https://scikit-learn.org/stable/modules/model_evaluation.html#balanced-accuracy-score

## Qual a diferença entre precisão e recall?

**Ideia:** **Precisão** responde “quando o modelo diz positivo, ele acerta?”. **Recall** responde “dos positivos que existem, quantos ele achou?”.

**Como funciona:**

A maioria dos classificadores gera uma pontuação, e o limiar transforma a pontuação em decisão. Com limiar baixo, quase tudo vira positivo: o recall sobe e a precisão cai. Com limiar alto, o modelo só afirma quando tem muita certeza.

A escolha depende do custo de cada erro: em triagem de doença, perder um caso é grave (priorize recall); em filtro de spam, apagar um e-mail legítimo é grave (priorize precisão).

**Para que serve:**

- priorizar precisão quando o alarme falso é caro
- priorizar recall quando perder um caso é grave
- ajustar o limiar

**Matemática:**

$$\text{precisão} = \frac{VP}{VP + FP}, \qquad \text{recall} = \frac{VP}{VP + FN}$$

VP, FP e FN: verdadeiros positivos, falsos positivos e falsos negativos.

**Exemplo numérico:**

Com VP = 40, FP = 10 e FN = 20: precisão 40/50 = 0,80 e recall 40/60 = 0,67.

**Gráfico:**

![Subir o limiar tende a aumentar a precisão e sempre reduz ou mantém o recall.](../img/precisao-recall.png)

*Subir o limiar tende a aumentar a precisão e sempre reduz ou mantém o recall.*

**Atenção:** A precisão nem sempre cresce de forma suave quando o limiar sobe.

Nível: básico
Fonte: https://scikit-learn.org/stable/modules/model_evaluation.html#precision-recall-f-measure-metrics

## O que é o F1-score e quando usar?

**Ideia:** É a **média harmônica** de precisão e recall: um único número que só é alto quando os dois são altos.

**Como funciona:**

A média harmônica é puxada para o menor valor, então um modelo não compensa um recall ruim com uma precisão ótima. Quando os dois erros têm pesos diferentes, usa-se a generalização F-beta: beta maior que 1 valoriza o recall.

**Para que serve:**

- classes desbalanceadas
- comparar modelos com um número
- quando os dois tipos de erro importam

**Matemática:**

$$F_1 = 2 \cdot \frac{P \cdot R}{P + R} = \frac{2VP}{2VP + FP + FN}$$

P: precisão; R: recall.

$$F_\beta = (1 + \beta^2)\cdot\frac{P \cdot R}{\beta^2 P + R}$$

Β: quanto o recall pesa em relação à precisão.

**Exemplo numérico:**

Com P = 0,80 e R = 0,67, F1 ≈ 0,73. Com P = 1 e R = 0,1, a média aritmética é 0,55, mas F1 ≈ 0,18.

**Gráfico:**

![Com precisão 0,9, a média harmônica despenca quando o recall é baixo; a aritmética não.](../img/f1.png)

*Com precisão 0,9, a média harmônica despenca quando o recall é baixo; a aritmética não.*

**Atenção:** O F1 ignora os verdadeiros negativos e depende do limiar escolhido.

Nível: intermediário
Fonte: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.f1_score.html

## O que são a curva ROC e a AUC?

**Ideia:** A **ROC** mostra o compromisso entre acertar positivos e gerar alarmes falsos em todos os limiares. A **AUC** é a área sob essa curva.

**Como funciona:**

Cada limiar gera um ponto (taxa de falsos positivos, taxa de verdadeiros positivos). A diagonal corresponde a sortear a resposta. A AUC tem uma leitura direta: é a probabilidade de um positivo escolhido ao acaso receber pontuação maior que um negativo escolhido ao acaso.

**Para que serve:**

- comparar classificadores sem fixar limiar
- avaliar ordenação por probabilidade
- escolher o limiar

**Matemática:**

$$TPR = \frac{VP}{VP+FN}, \qquad FPR = \frac{FP}{FP+VN}$$

TPR: taxa de verdadeiros positivos (recall); FPR: taxa de falsos positivos.

**Exemplo numérico:**

AUC 0,90 significa que em 90% dos pares (positivo, negativo) o positivo recebe a maior pontuação.

**Gráfico:**

![Quanto mais a curva se aproxima do canto superior esquerdo, melhor.](../img/roc.png)

*Quanto mais a curva se aproxima do canto superior esquerdo, melhor.*

**Atenção:** Com muito desbalanceamento, uma AUC alta pode esconder baixa precisão: olhe também a curva precisão-recall.

Nível: intermediário
Fonte: https://scikit-learn.org/stable/modules/model_evaluation.html#roc-metrics

## Qual a diferença entre MAE e RMSE?

**Ideia:** As duas medem o erro típico de uma regressão na unidade do alvo. O **RMSE** penaliza erros grandes mais que o **MAE**.

**Como funciona:**

O MAE é a média dos erros em valor absoluto e se relaciona com a mediana. O RMSE eleva ao quadrado antes da média e tira a raiz no fim; minimizá-lo leva à média condicional e o torna sensível a outliers.

**Para que serve:**

- MAE quando há outliers
- RMSE quando erro grande é muito pior
- comparar modelos de regressão

**Matemática:**

$$MAE = \frac{1}{n}\sum_{i=1}^{n} |y_i - \hat{y}_i|$$

Y: valor real; ŷ: valor previsto.

$$RMSE = \sqrt{\frac{1}{n}\sum_{i=1}^{n} (y_i - \hat{y}_i)^2}$$

N: número de amostras.

**Exemplo numérico:**

Para os erros 1, 1, 1 e 9: MAE = 3, enquanto RMSE = √21 ≈ 4,58. O erro 9 domina o RMSE.

**Gráfico:**

![No erro quadrático, um erro grande pesa muito mais que vários pequenos.](../img/mae-rmse.png)

*No erro quadrático, um erro grande pesa muito mais que vários pequenos.*

**Atenção:** RMSE é sempre maior ou igual ao MAE; uma diferença grande indica alguns erros muito altos.

Nível: intermediário
Fonte: https://scikit-learn.org/stable/modules/model_evaluation.html#regression-metrics

## O que é validação cruzada (k-fold)?

**Ideia:** Divide os dados em k partes e treina k vezes, avaliando cada vez em uma parte diferente.

**Como funciona:**

Todo exemplo é usado para treinar e para avaliar, mas nunca ao mesmo tempo. A média das k notas estima o desempenho, e o desvio mostra o quanto ele varia. Valores comuns de k são 5 e 10. Com classes desbalanceadas, a versão estratificada mantém a proporção em cada parte.

**Para que serve:**

- conjuntos pequenos
- estimativa mais estável
- escolher hiperparâmetros

**Matemática:**

$$CV = \frac{1}{k}\sum_{i=1}^{k} m_i$$

Mi: métrica obtida na rodada i.

**Exemplo numérico:**

Notas 0,81, 0,79, 0,84, 0,80 e 0,81: média 0,81. Com 1000 amostras e k = 5, cada rodada treina com 800 e valida com 200.

**Gráfico:**

![Cada parte serve de validação uma vez.](../img/kfold.png)

*Cada parte serve de validação uma vez.*

**Atenção:** Em séries temporais não embaralhe, e faça todo o pré-processamento dentro de cada rodada.

**Exemplo em código:**

```python
from sklearn.model_selection import cross_val_score
notas = cross_val_score(modelo, X, y, cv=5)
print(notas.mean())
```

Nível: intermediário
Fonte: https://scikit-learn.org/stable/modules/cross_validation.html

## O que é a perda de entropia cruzada?

**Ideia:** Mede o quanto as probabilidades previstas se afastam da resposta correta. Só a probabilidade dada à **classe certa** entra na conta.

**Como funciona:**

Como o rótulo é um vetor com 1 na classe correta e 0 nas demais, a soma se reduz a −ln p. Acertar com confiança dá perda perto de zero; errar com confiança gera perda enorme. Combinada com softmax, o gradiente em relação aos logits fica simplesmente p − y.

**Para que serve:**

- treinar classificadores
- modelos de linguagem
- acompanhar a convergência

**Matemática:**

$$L = -\sum_{c=1}^{C} y_c \ln p_c$$

Y: rótulo one-hot; p: probabilidade prevista; C: número de classes.

$$\frac{\partial L}{\partial z_c} = p_c - y_c$$

Z: logits antes do softmax.

**Exemplo numérico:**

Se a classe certa recebe p = 0,9, L ≈ 0,105. Com p = 0,659, L ≈ 0,417. Com p = 0,01, L ≈ 4,6.

**Gráfico:**

![A perda cresce muito quando a probabilidade da classe certa se aproxima de zero.](../img/entropia-cruzada.png)

*A perda cresce muito quando a probabilidade da classe certa se aproxima de zero.*

**Atenção:** Em bibliotecas como PyTorch, CrossEntropyLoss recebe logits; não aplique softmax antes.

Nível: intermediário
Fonte: https://d2l.ai/chapter_linear-classification/softmax-regression.html

## O que é vazamento de dados (data leakage)?

**Ideia:** Informação do teste ou do futuro entra no treino. O modelo parece ótimo na avaliação e falha em produção.

**Para que serve:**

- ajustar normalização só no treino
- usar pipelines
- revisar colunas derivadas do alvo

**Atenção:** Calcular a média com todos os dados antes de dividir já é vazamento.

**Exemplo:**

```python
from sklearn.pipeline import make_pipeline
modelo = make_pipeline(StandardScaler(), LogisticRegression())
modelo.fit(X_tr, y_tr)
```

Nível: intermediário
Fonte: https://scikit-learn.org/stable/common_pitfalls.html#data-leakage
