# Matemática > Métodos numéricos

## Por que 0,1 + 0,2 não é exatamente 0,3 no computador?

**Ideia:** Números em **ponto flutuante** (IEEE 754) têm precisão finita, e muitos decimais não são exatos em binário.

**Como funciona:**

Um double tem 1 bit de sinal, 11 de expoente e 52 de fração. O espaçamento entre números cresce com a magnitude, e cada operação arredonda.

**Para que serve:**

- comparar com tolerância
- evitar float para dinheiro
- entender NaN e infinito

**Matemática:**

$$x = \pm (1.d_1 d_2 \ldots d_{52})_2 \times 2^{e}, \qquad \varepsilon = 2^{-52} \approx 2{,}2 \times 10^{-16}$$

Ε: distância de 1 ao próximo double.

**Exemplo numérico:**

0,1 + 0,2 resulta em 0,30000000000000004.

**Gráfico:**

![O espaçamento entre doubles cresce com o valor.](../img/ulp.png)

*O espaçamento entre doubles cresce com o valor.*

**Atenção:** Subtrair números quase iguais cancela dígitos significativos.

**Exemplo em código:**

```python
import math
math.isclose(0.1 + 0.2, 0.3)  # True
```

Nível: básico
Fonte: Numerical Algorithms, Justin Solomon, p. 53 do PDF

## O que é o número de condição de uma matriz?

**Ideia:** Mede o quanto erros na entrada podem ser **ampliados** na solução.

**Como funciona:**

É a razão entre o maior e o menor esticamento que a matriz aplica a um vetor. Perto de 1 é bem condicionada; muito grande, a solução é instável.

**Para que serve:**

- diagnosticar sistemas instáveis
- escolher o método
- justificar regularização

**Matemática:**

$$\text{cond}(A) = \frac{\sigma_{\max}}{\sigma_{\min}}$$

Σ: valores singulares de A (norma 2).

**Exemplo numérico:**

diag(1, 0,001) tem condição 1000: perdem-se cerca de 3 dígitos no pior caso.

**Gráfico:**

![A matriz transforma o círculo em uma elipse alongada.](../img/condicao.png)

*A matriz transforma o círculo em uma elipse alongada.*

**Atenção:** É propriedade do problema; um algoritmo melhor não o elimina. As equações normais elevam a condição ao quadrado.

Nível: avançado
Fonte: Numerical Algorithms, Justin Solomon, p. 108 do PDF

## Para que serve a decomposição LU?

**Ideia:** Fatora A em uma triangular **inferior** L e uma **superior** U.

**Como funciona:**

É a eliminação gaussiana guardada. Resolver Ax = b vira duas substituições baratas, úteis quando há vários vetores b.

**Para que serve:**

- sistemas lineares
- determinantes
- reaproveitar a fatoração

**Matemática:**

$$PA = LU, \qquad Ly = Pb, \qquad Ux = y$$

P: permutação do pivoteamento.

**Exemplo numérico:**

Fatorar uma matriz 1000x1000 custa cerca de 670 milhões de operações; cada novo b, cerca de 2 milhões.

**Atenção:** Sem pivoteamento pode falhar ou perder precisão. Não calcule a inversa para resolver sistemas.

**Exemplo em código:**

```python
from scipy.linalg import lu_factor, lu_solve
x = lu_solve(lu_factor(A), b)
```

Nível: intermediário
Fonte: Numerical Algorithms, Justin Solomon, p. 85 do PDF

## Por que usar QR em mínimos quadrados?

**Ideia:** A = QR, com Q **ortogonal** e R triangular, evita formar AᵀA.

**Como funciona:**

Matrizes ortogonais não ampliam erros. O problema vira um sistema triangular. Householder constrói a fatoração com reflexões e é numericamente estável.

**Para que serve:**

- regressão linear
- ajuste de curvas
- calibração

**Matemática:**

$$\min_x \lVert Ax - b \rVert^2 \;\Rightarrow\; Rx = Q^{\top} b$$

Q: colunas ortonormais; R: triangular superior.

**Exemplo numérico:**

Se cond(A) = 10⁴, AᵀA tem condição 10⁸.

**Atenção:** É mais cara que resolver as equações normais; a troca é pela estabilidade.

**Exemplo em código:**

```python
Q, R = np.linalg.qr(A)
x = np.linalg.solve(R, Q.T @ b)
```

Nível: avançado
Fonte: Numerical Algorithms, Justin Solomon, p. 124 do PDF

## Como o método da potência acha o maior autovalor?

**Ideia:** Multiplica repetidamente um vetor pela matriz e o **normaliza**.

**Como funciona:**

A componente na direção do autovalor de maior módulo cresce mais que as outras e acaba dominando. A velocidade depende da razão entre os dois maiores.

**Para que serve:**

- PageRank
- componente principal
- matrizes grandes e esparsas

**Matemática:**

$$v_{k+1} = \frac{A v_k}{\lVert A v_k \rVert}, \qquad \lambda \approx v_k^{\top} A v_k$$

V: estimativa do autovetor.

**Exemplo numérico:**

Com A = diag(2, 1) e v = (1, 1): após 3 passos a direção é proporcional a (8, 1).

**Gráfico:**

![O erro cai a cada iteração.](../img/potencia.png)

*O erro cai a cada iteração.*

**Atenção:** Falha se os dois maiores autovalores têm o mesmo módulo.

Nível: intermediário
Fonte: Numerical Algorithms, Justin Solomon, p. 142 do PDF

## Para que serve a decomposição em valores singulares (SVD)?

**Ideia:** Escreve qualquer matriz como **rotação, escala e rotação**.

**Como funciona:**

Os valores singulares, em ordem, mostram o quanto cada direção importa. Manter os k maiores dá a melhor aproximação de posto k.

**Para que serve:**

- PCA
- compressão
- pseudoinversa e mínimos quadrados

**Matemática:**

$$A = U\Sigma V^{\top}, \qquad A_k = \sum_{i=1}^{k} \sigma_i u_i v_i^{\top}$$

U, V: ortogonais; σ: valores singulares.

**Exemplo numérico:**

Uma imagem 512x512 aproximada com k = 50 guarda 51.250 números em vez de 262.144.

**Gráfico:**

![Aproximações de posto baixo de uma imagem.](../img/svd.png)

*Aproximações de posto baixo de uma imagem.*

**Atenção:** Em PCA, centralize os dados antes.

Nível: avançado
Fonte: Numerical Algorithms, Justin Solomon, p. 155 do PDF

## Como o método de Newton encontra raízes?

**Ideia:** Aproxima a função pela **reta tangente** e usa onde a reta cruza zero.

**Como funciona:**

Perto de uma raiz simples, converge de forma quadrática: o número de dígitos corretos quase dobra a cada passo. Aplicado à derivada, serve para otimização.

**Para que serve:**

- raízes
- otimização
- raiz quadrada em bibliotecas

**Matemática:**

$$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}$$

F': derivada.

**Exemplo numérico:**

Para x² − 2 a partir de 1: 1,5, 1,41667 e 1,414216.

**Gráfico:**

![As tangentes levam à raiz.](../img/newton.png)

*As tangentes levam à raiz.*

**Atenção:** Pode divergir longe da raiz ou quando a derivada é quase zero.

Nível: intermediário
Fonte: Numerical Algorithms, Justin Solomon, p. 175 do PDF

## Por que o gradiente conjugado supera o gradiente descendente em sistemas lineares?

**Ideia:** Escolhe direções **conjugadas**, que não desfazem o progresso anterior.

**Como funciona:**

Vale para matrizes simétricas positivas definidas. Só precisa do produto matriz-vetor e de memória constante; em aritmética exata termina em no máximo n passos.

**Para que serve:**

- sistemas esparsos grandes
- simulação
- processamento de imagens

**Matemática:**

$$\min_x \tfrac{1}{2} x^{\top}Ax - b^{\top}x, \qquad p_i^{\top} A\, p_j = 0 \;\; (i \ne j)$$

P: direções de busca.

**Exemplo numérico:**

Em um problema 2x2, chega à solução em 2 passos.

**Gráfico:**

![Gradiente descendente em zigue-zague contra gradiente conjugado.](../img/cg.png)

*Gradiente descendente em zigue-zague contra gradiente conjugado.*

**Atenção:** Matriz mal condicionada pede pré-condicionador.

Nível: avançado
Fonte: Numerical Algorithms, Justin Solomon, p. 241 do PDF

## Para que servem os multiplicadores de Lagrange?

**Ideia:** Otimizam uma função sujeita a **restrições de igualdade**.

**Como funciona:**

No ótimo, o gradiente do objetivo é paralelo ao da restrição. O multiplicador indica quanto o ótimo mudaria se a restrição fosse relaxada. Com desigualdades, usam-se as condições KKT.

**Para que serve:**

- SVM
- PCA
- alocação com orçamento

**Matemática:**

$$\Lambda(x, \lambda) = f(x) - \lambda\, g(x), \qquad \nabla_x \Lambda = 0,\; g(x) = 0$$

F: objetivo; g: restrição; λ: multiplicador.

**Exemplo numérico:**

Maximizar xy com x + y = 10: x = y = 5 e λ = 5.

**Gráfico:**

![A curva de nível toca a restrição no ótimo.](../img/lagrange.png)

*A curva de nível toca a restrição no ótimo.*

**Atenção:** As condições são necessárias; confira se o ponto é máximo ou mínimo.

Nível: intermediário
Fonte: Numerical Algorithms, Justin Solomon, p. 211 do PDF
