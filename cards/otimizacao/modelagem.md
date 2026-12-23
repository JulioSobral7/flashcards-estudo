# Otimização > Modelagem

## O que define um modelo de programação linear?

**Ideia:** **Variáveis de decisão**, um objetivo linear e restrições lineares.

**Como funciona:**

A região viável é um polígono (em mais dimensões, um poliedro), e, se há ótimo, algum vértice é ótimo. Simplex e métodos de ponto interior resolvem.

**Para que serve:**

- mistura de produtos
- alocação de recursos
- escalas

**Matemática:**

$$\max\; c^{\top}x \quad \text{sujeito a}\quad Ax \le b,\; x \ge 0$$

X: decisões; c: lucros; A, b: restrições.

**Exemplo numérico:**

Maximizar 3x + 5y com x ≤ 4, 2y ≤ 12 e 3x + 2y ≤ 18: ótimo em (2, 6), valor 36.

**Gráfico:**

![Região viável e ponto ótimo.](../img/pl.png)

*Região viável e ponto ótimo.*

**Atenção:** Exige proporcionalidade e aditividade; decisões inteiras mudam o problema.

**Exemplo em código:**

```python
from scipy.optimize import linprog
r = linprog([-3, -5], A_ub=[[1, 0], [0, 2], [3, 2]], b_ub=[4, 12, 18])
```

Nível: básico
Fonte: Optimization Modelling: A Practical Approach, Sarker e Newton, p. 38 do PDF

## Como modelar "ou uma restrição ou a outra" com variável binária?

**Ideia:** Usa-se uma **binária** e uma constante grande M que desliga a restrição não escolhida.

**Como funciona:**

Quando y é 0, vale a primeira e a segunda fica folgada; quando y é 1, o contrário.

**Para que serve:**

- ordem de tarefas em uma máquina
- custos fixos
- decisões sim ou não

**Matemática:**

$$f_1(x) \le b_1 + M y, \qquad f_2(x) \le b_2 + M(1-y), \qquad y \in \{0,1\}$$

M: número maior que qualquer violação possível.

**Exemplo numérico:**

“x ≤ 2 ou x ≥ 8” vira x ≤ 2 + My e −x ≤ −8 + M(1 − y).

**Atenção:** M grande demais causa problemas numéricos e enfraquece a relaxação.

Nível: avançado
Fonte: Optimization Modelling: A Practical Approach, Sarker e Newton, p. 350 do PDF

## O que é o problema da mochila?

**Ideia:** Escolher itens para **maximizar o valor** sem passar da capacidade.

**Como funciona:**

Na versão 0/1 cada item entra ou não. É NP-difícil, mas há programação dinâmica pseudopolinomial.

**Para que serve:**

- orçamento de projetos
- carga
- corte de material

**Matemática:**

$$\max \sum_i v_i x_i \quad \text{s.a.}\quad \sum_i w_i x_i \le W,\; x_i \in \{0,1\}$$

V: valor; w: peso; W: capacidade.

**Exemplo numérico:**

Pesos (2, 3, 4), valores (3, 4, 5) e W = 5: os dois primeiros, valor 7.

**Atenção:** Escolher pela razão valor/peso é ótimo só na versão fracionária.

Nível: intermediário
Fonte: Optimization Modelling: A Practical Approach, Sarker e Newton, p. 187 do PDF

## Como se formula o problema do transporte?

**Ideia:** Enviar mercadoria de **origens a destinos** com custo mínimo.

**Como funciona:**

Cada variável é a quantidade em uma rota. A oferta limita cada origem e a demanda precisa ser atendida. Se os totais diferem, cria-se uma origem ou um destino fictício.

**Para que serve:**

- logística
- distribuição de fábricas
- alocação

**Matemática:**

$$\min \sum_{i,j} c_{ij} x_{ij}, \quad \sum_j x_{ij} \le s_i, \quad \sum_i x_{ij} \ge d_j, \quad x_{ij} \ge 0$$

S: oferta; d: demanda; c: custo unitário.

**Exemplo numérico:**

Duas fábricas e três lojas geram 6 variáveis e 5 restrições de oferta e demanda.

**Atenção:** Com ofertas e demandas inteiras, há solução ótima inteira.

Nível: intermediário
Fonte: Optimization Modelling: A Practical Approach, Sarker e Newton, p. 116 do PDF

## O que o problema dual informa?

**Ideia:** Todo problema linear tem um **dual**, cujas variáveis são o preço de cada recurso.

**Como funciona:**

Cada restrição do primal vira uma variável do dual. No ótimo, os valores dos objetivos coincidem. O preço-sombra diz quanto o lucro sobe com uma unidade a mais do recurso.

**Para que serve:**

- análise de sensibilidade
- decidir se vale comprar recurso
- provar otimalidade

**Matemática:**

$$\max c^{\top}x,\; Ax \le b \;\;\Longleftrightarrow\;\; \min b^{\top}y,\; A^{\top}y \ge c,\; y \ge 0$$

Y: preços-sombra.

**Exemplo numérico:**

No exemplo do card de programação linear, y = (0, 1,5, 1) e o dual também vale 36.

**Atenção:** O preço-sombra só vale dentro de um intervalo de variação.

Nível: avançado
Fonte: Optimization Modelling: A Practical Approach, Sarker e Newton, p. 166 do PDF

## O que é goal programming?

**Ideia:** Trata vários objetivos como **metas** e minimiza os desvios.

**Como funciona:**

Cada meta vira uma restrição flexível com desvio para cima e para baixo. Pesos ou prioridades dizem o que dói mais.

**Para que serve:**

- orçamento e produção ao mesmo tempo
- planejamento
- metas conflitantes

**Matemática:**

$$\min \sum_k (w_k^- d_k^- + w_k^+ d_k^+) \quad \text{s.a.}\quad f_k(x) + d_k^- - d_k^+ = g_k$$

G: meta; d: desvios não negativos; w: pesos.

**Exemplo numérico:**

Meta de 100 e resultado 90: desvio para baixo 10, para cima 0.

**Atenção:** Os pesos mudam a solução; compare unidades diferentes com cuidado.

Nível: intermediário
Fonte: Optimization Modelling: A Practical Approach, Sarker e Newton, p. 80 do PDF
