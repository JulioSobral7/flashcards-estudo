# Visão computacional > Filtros, convolução e bordas

## O que é uma convolução em uma imagem e para que serve?

**Ideia:** deslizar uma pequena matriz (o *kernel*) sobre a imagem. Cada pixel de saída é a soma ponderada dos vizinhos pelos valores do kernel.

**Para que serve** (depende dos pesos):

- borrar (suavizar ruído)
- realçar detalhes
- detectar bordas
- extrair características nas CNNs, onde os pesos são aprendidos no treinamento

**Forma contínua** (integral dupla):

$$(f * h)(x, y) = \int_{-\infty}^{\infty}\int_{-\infty}^{\infty} f(u, v)\, h(x - u,\, y - v)\, du\, dv$$

**Forma discreta** (em pixels, a integral vira soma), para um kernel de tamanho (2a+1) × (2b+1):

$$g(x, y) = \sum_{i=-a}^{a}\sum_{j=-b}^{b} h(i, j)\, f(x - i,\, y - j)$$

| Símbolo | Significado |
|---|---|
| f | imagem de entrada |
| h | kernel |
| g | imagem de saída |

Os sinais de menos indicam que o kernel é **espelhado**. Sem o espelhamento, a operação é a **correlação**.

**Exemplo em Python:**

```python
import cv2
import numpy as np

img = cv2.imread("foto.jpg", cv2.IMREAD_GRAYSCALE)
kernel = np.ones((3, 3), np.float32) / 9   # média 3x3: borra a imagem
# filter2D calcula correlação:
# igual à convolução se o kernel for simétrico
saida = cv2.filter2D(img, -1, kernel)
```

**Gráfico:**

![Imagem original, borrada pela média 3x3 e com bordas detectadas](../../docs/img/convolucao.png)

Nível: básico
Fonte: https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html

## Qual a diferença entre filtro de média, gaussiano e mediana?

**Ideia:** Os três suavizam ruído olhando a vizinhança. **Média** e **gaussiano** fazem somas ponderadas; **mediana** ordena os valores e pega o do meio.

**Como funciona:**

A média trata todos os vizinhos igualmente e borra bastante. O gaussiano dá mais peso ao centro, com σ controlando o borrão. A mediana ignora valores extremos e preserva melhor as bordas.

**Para que serve:**

- gaussiano para ruído comum
- mediana para ruído sal e pimenta
- média quando simplicidade basta

**Matemática:**

$$G(x,y) = \frac{1}{2\pi\sigma^2}\, e^{-\frac{x^2+y^2}{2\sigma^2}}$$

Σ: desvio padrão; (x, y): distância ao centro do kernel.

$$K_{3\times3} = \frac{1}{16}\begin{bmatrix}1&2&1\\2&4&2\\1&2&1\end{bmatrix}$$

Aproximação inteira comum do gaussiano.

**Exemplo numérico:**

Vizinhança 10, 12, 11, 13, 255, 12, 11, 10, 12: a média é 38,4, puxada pelo ruído; a mediana é 12.

**Gráfico:**

![No ruído sal e pimenta, a mediana é claramente melhor.](../img/suavizacao.png)

*No ruído sal e pimenta, a mediana é claramente melhor.*

**Atenção:** A mediana não é linear, portanto não é uma convolução.

**Exemplo em código:**

```python
g = cv2.GaussianBlur(img, (5, 5), 0)
m = cv2.medianBlur(img, 5)
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html

## Como o operador de Sobel detecta bordas?

**Ideia:** Uma borda é uma mudança brusca de intensidade. Sobel estima a **derivada** da imagem em x e em y com dois kernels 3x3.

**Como funciona:**

Cada kernel combina uma diferença (derivada) em uma direção com uma suavização na outra, o que reduz o efeito do ruído. Da dupla (Gx, Gy) saem a força da borda e a direção em que a intensidade cresce, perpendicular à borda.

**Para que serve:**

- achar contornos
- medir direção das bordas
- base do Canny

**Matemática:**

$$S_x = \begin{bmatrix}-1&0&1\\-2&0&2\\-1&0&1\end{bmatrix}, \qquad S_y = S_x^\top$$

Kernels das derivadas.

$$G = \sqrt{G_x^2 + G_y^2}, \qquad \theta = \text{atan2}(G_y, G_x)$$

G: magnitude; θ: direção do gradiente.

**Exemplo numérico:**

Num recorte 3x3 com as duas primeiras colunas 0 e a terceira 255: Gx = 255 · (1 + 2 + 1) = 1020 e Gy = 0.

**Gráfico:**

![Gx responde a bordas verticais; Gy, às horizontais.](../img/sobel.png)

*Gx responde a bordas verticais; Gy, às horizontais.*

**Atenção:** Use saída com sinal (CV_64F); em uint8 as transições negativas são perdidas.

**Exemplo em código:**

```python
gx = cv2.Sobel(cinza, cv2.CV_64F, 1, 0)
gy = cv2.Sobel(cinza, cv2.CV_64F, 0, 1)
mag = cv2.magnitude(gx, gy)
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/d5/d0f/tutorial_py_gradients.html

## Quais são as etapas do detector de Canny?

**Ideia:** Canny produz bordas **finas e conectadas** em quatro etapas.

**Como funciona:**

(1) Suavização gaussiana. (2) Gradiente com Sobel, obtendo magnitude e direção. (3) Supressão de não máximos: só fica o pixel que é o maior na direção do gradiente, afinando a borda. (4) Histerese: acima do limiar alto é borda; abaixo do baixo é descartado; entre os dois só fica se estiver ligado a uma borda forte.

**Para que serve:**

- bordas finas e limpas
- contornos
- pré-processamento de formas

**Matemática:**

$$G = \sqrt{G_x^2 + G_y^2}$$

Magnitude usada nas etapas 3 e 4.

**Exemplo numérico:**

Com limiares 60 e 150: magnitude 200 é borda; 40 é descartada; 100 só fica se conectada a uma borda forte.

**Gráfico:**

![Suavizar antes reduz as bordas falsas criadas pelo ruído.](../img/canny.png)

*Suavizar antes reduz as bordas falsas criadas pelo ruído.*

**Atenção:** Uma razão de 2:1 ou 3:1 entre os limiares é um bom ponto de partida.

**Exemplo em código:**

```python
bordas = cv2.Canny(cinza, 100, 200)
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/da/d22/tutorial_py_canny.html

## O que são operações morfológicas?

**Ideia:** Processam **formas** em imagens binárias deslizando um elemento estruturante.

**Como funciona:**

A **erosão** mantém um pixel só se o elemento inteiro couber no objeto, então o objeto encolhe. A **dilatação** acende o pixel se o elemento tocar o objeto, então ele cresce. Abertura (erosão e depois dilatação) remove pontos pequenos; fechamento (o inverso) tampa buracos pequenos.

**Para que serve:**

- remover pontos de ruído (abertura)
- fechar buracos (fechamento)
- separar objetos encostados

**Matemática:**

$$A \ominus B = \{ z \mid B_z \subseteq A \}, \qquad A \oplus B = \{ z \mid \hat{B}_z \cap A \neq \varnothing \}$$

A: objeto; B: elemento estruturante; Bz: B deslocado para z.

$$A \circ B = (A \ominus B) \oplus B, \qquad A \bullet B = (A \oplus B) \ominus B$$

Abertura e fechamento.

**Exemplo numérico:**

Um quadrado de 10x10 erodido por um elemento 3x3 vira 8x8; dilatado, vira 12x12.

**Gráfico:**

![A abertura remove os pontos isolados sem encolher o quadrado.](../img/morfologia.png)

*A abertura remove os pontos isolados sem encolher o quadrado.*

**Atenção:** O tamanho do elemento define o que é considerado “pequeno”.

**Exemplo em código:**

```python
k = np.ones((3, 3), np.uint8)
limpa = cv2.morphologyEx(mascara, cv2.MORPH_OPEN, k)
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/d9/d61/tutorial_py_morphological_ops.html
