# Visão computacional > Imagem digital e espaços de cor

## Como uma imagem digital é representada?

**Ideia:** É uma **matriz de pixels**. Em tons de cinza há um número por pixel; em cor, normalmente três canais.

**Como funciona:**

Cada pixel de 8 bits vai de 0 (escuro) a 255 (claro). A forma do array é (altura, largura, canais), e a origem fica no canto superior esquerdo. Redes neurais costumam receber os valores convertidos para ponto flutuante e normalizados.

**Para que serve:**

- acessar e recortar regiões
- calcular memória
- preparar entradas de redes

**Matemática:**

$$\text{bytes} = H \times W \times C \times \frac{\text{bits}}{8}$$

H: altura; W: largura; C: canais.

**Exemplo numérico:**

Uma imagem Full HD colorida de 8 bits ocupa 1080 · 1920 · 3 = 6.220.800 bytes, cerca de 6 MB sem compressão.

**Atenção:** No NumPy, o índice é [linha, coluna], ou seja, [y, x].

**Exemplo em código:**

```python
img = cv2.imread("foto.jpg")
print(img.shape, img.dtype)  # (alt, larg, 3) uint8
recorte = img[10:110, 20:220]
```

Nível: básico
Fonte: https://docs.opencv.org/4.x/d3/df2/tutorial_py_basic_ops.html

## Por que o OpenCV usa BGR e o que isso muda?

**Ideia:** cv2.imread devolve os canais na ordem azul, verde, vermelho. Muitas outras bibliotecas esperam RGB.

**Para que serve:**

- mostrar imagens no matplotlib
- alimentar modelos treinados em RGB
- evitar cores trocadas

**Atenção:** O erro não gera exceção, só resultado ruim.

**Exemplo:**

```python
rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
```

Nível: básico
Fonte: https://docs.opencv.org/4.x/df/d9d/tutorial_py_colorspaces.html

## Quando usar o espaço de cor HSV?

**Ideia:** HSV separa **matiz** (qual cor), **saturação** (quão pura) e **valor** (quão clara), o que facilita selecionar cores.

**Como funciona:**

Em BGR, uma sombra muda os três canais ao mesmo tempo. Em HSV, muda principalmente o V, e o matiz fica quase estável. Para segmentar uma cor, define-se uma faixa de H e limites mínimos de S e V, para excluir cinzas e regiões muito escuras.

**Para que serve:**

- segmentar objetos por cor
- rastrear marcadores
- ajustar saturação

**Matemática:**

$$V = \max(R, G, B), \qquad S = \frac{V - \min(R, G, B)}{V}$$

Com R, G e B entre 0 e 1; S vale 0 quando V é 0.

**Exemplo numérico:**

Laranja RGB (255, 128, 0): matiz de cerca de 30°, que no OpenCV vira H = 15, com S e V máximos (255).

**Gráfico:**

![O matiz percorre as cores; no OpenCV vai até 179.](../img/hsv.png)

*O matiz percorre as cores; no OpenCV vai até 179.*

**Atenção:** O vermelho fica nas duas pontas da faixa de matiz e precisa de dois intervalos.

**Exemplo em código:**

```python
hsv = cv2.cvtColor(img, cv2.COLOR_BGR2HSV)
verde = cv2.inRange(hsv, (40, 50, 50), (80, 255, 255))
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/df/d9d/tutorial_py_colorspaces.html

## O que é um histograma e o que faz a equalização?

**Ideia:** O **histograma** conta quantos pixels há em cada intensidade. A **equalização** espalha essas intensidades para usar melhor a faixa de 0 a 255.

**Como funciona:**

A transformação usa a distribuição acumulada: cada nível é levado a uma posição proporcional à fração de pixels que são menores ou iguais a ele. Regiões do histograma muito povoadas são esticadas, o que aumenta o contraste ali.

**Para que serve:**

- imagens escuras ou lavadas
- escolher limiares
- pré-processamento

**Matemática:**

$$s_k = \text{round}\left(\frac{cdf(k) - cdf_{\min}}{N - cdf_{\min}}\,(L - 1)\right)$$

Cdf: contagem acumulada; N: total de pixels; L: 256 níveis.

**Exemplo numérico:**

Se metade dos pixels é menor ou igual ao nível 90 (e o nível mínimo tem poucos pixels), o 90 passa a ser cerca de 128.

**Gráfico:**

![Uma imagem de baixo contraste antes e depois, com os histogramas.](../img/equalizacao.png)

*Uma imagem de baixo contraste antes e depois, com os histogramas.*

**Atenção:** A equalização pode realçar ruído; o CLAHE trabalha por regiões e limita o contraste.

**Exemplo em código:**

```python
cinza = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
realcada = cv2.equalizeHist(cinza)
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/d5/daf/tutorial_py_histogram_equalization.html

## O que é limiarização (thresholding)?

**Ideia:** Compara cada pixel com um limiar T e produz uma imagem com apenas dois valores.

**Como funciona:**

O desafio é escolher T. O método de **Otsu** testa todos os limiares e fica com o que mais separa os dois grupos, isto é, maximiza a variância entre classes. Funciona bem quando o histograma tem dois picos claros.

**Para que serve:**

- separar objeto e fundo
- ler documentos
- criar máscaras

**Matemática:**

$$g(x,y) = 255 \text{ se } f(x,y) > T, \text{ senão } 0$$

F: imagem de entrada; g: saída.

$$\sigma_b^2(T) = \omega_0(T)\,\omega_1(T)\,\left[\mu_0(T) - \mu_1(T)\right]^2$$

Ω: fração de pixels de cada classe; μ: intensidade média de cada classe.

**Exemplo numérico:**

Metade dos pixels com média 50 e metade com média 170: a variância entre classes é 0,5 · 0,5 · 120² = 3600.

**Gráfico:**

![O limiar de Otsu cai no vale entre o fundo e os objetos.](../img/otsu.png)

*O limiar de Otsu cai no vale entre o fundo e os objetos.*

**Atenção:** Com iluminação desigual, um limiar único falha; use limiar adaptativo.

**Exemplo em código:**

```python
_, mascara = cv2.threshold(
    cinza, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)
```

Nível: básico
Fonte: https://docs.opencv.org/4.x/d7/d4d/tutorial_py_thresholding.html
