# Visão computacional > Features

## O que é uma feature (característica) local?

**Ideia:** É um ponto ou região fácil de reencontrar em outra imagem, como um canto. O descritor resume sua vizinhança em um vetor.

**Para que serve:**

- casar imagens
- montar panoramas
- rastrear objetos

**Atenção:** Regiões lisas e bordas retas são ambíguas; cantos são melhores.

Nível: básico
Fonte: https://docs.opencv.org/4.x/df/d54/tutorial_py_features_meaning.html

## Como funciona o detector de cantos de Harris?

**Ideia:** Um **canto** é um ponto em que a janela muda muito quando deslocada em qualquer direção.

**Como funciona:**

Harris resume os gradientes da vizinhança numa matriz 2x2. Seus autovalores indicam a variação em duas direções: os dois pequenos, região lisa; um grande, borda; os dois grandes, canto. A resposta R evita calcular os autovalores.

**Para que serve:**

- rastreamento
- calibração
- alinhamento

**Matemática:**

$$M = \sum_{x,y} w(x,y) \begin{bmatrix} I_x^2 & I_x I_y \\ I_x I_y & I_y^2 \end{bmatrix}$$

Ix, Iy: derivadas; w: janela de pesos.

$$R = \det(M) - k\,(\text{tr}\,M)^2$$

K: constante, normalmente de 0,04 a 0,06.

**Exemplo numérico:**

Com k = 0,04: autovalores (10, 10) dão R = 84 (canto); (10, 0) dão R = −4 (borda).

**Gráfico:**

![Os pontos vermelhos têm resposta R alta.](../img/harris.png)

*Os pontos vermelhos têm resposta R alta.*

**Atenção:** É invariante a rotação, mas não a escala.

**Exemplo em código:**

```python
r = cv2.cornerHarris(np.float32(cinza), 2, 3, 0.04)
cantos = r > 0.01 * r.max()
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/dc/d0d/tutorial_py_features_harris.html

## O que são SIFT e ORB?

**Ideia:** Detectam pontos e geram descritores. SIFT é robusto a escala e rotação; ORB é binário e muito mais rápido.

**Para que serve:**

- SIFT quando a precisão importa
- ORB em tempo real ou dispositivos fracos
- casamento de imagens

**Atenção:** Descritores binários se comparam com distância de Hamming.

**Exemplo:**

```python
orb = cv2.ORB_create()
pontos, desc = orb.detectAndCompute(cinza, None)
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/d1/d89/tutorial_py_orb.html

## Para que serve o RANSAC?

**Ideia:** Ajusta um modelo a dados com muitos **outliers**, procurando a hipótese com mais pontos em acordo.

**Como funciona:**

Repete: sorteia o mínimo de pontos necessário (2 para reta, 4 para homografia), ajusta o modelo, conta os **inliers** dentro de um limiar e guarda o melhor. No fim, reajusta usando todos os inliers.

**Para que serve:**

- estimar homografia
- descartar casamentos falsos
- ajustar retas

**Matemática:**

$$N = \frac{\log(1-p)}{\log(1-w^n)}$$

N: iterações; p: confiança desejada; w: fração de inliers; n: pontos por amostra.

**Exemplo numérico:**

Para homografia (n = 4), metade de inliers e p = 0,99: cerca de 72 iterações.

**Gráfico:**

![Os outliers desviam os mínimos quadrados, mas não o RANSAC.](../img/ransac.png)

*Os outliers desviam os mínimos quadrados, mas não o RANSAC.*

**Atenção:** O limiar de erro é decisivo: baixo demais descarta pontos bons, alto demais aceita ruins.

**Exemplo em código:**

```python
H, inliers = cv2.findHomography(src, dst, cv2.RANSAC, 5.0)
```

Nível: avançado
Fonte: https://docs.opencv.org/4.x/d1/de0/tutorial_py_feature_homography.html

## O que é o descritor HOG?

**Ideia:** Descreve a forma pela distribuição das **orientações dos gradientes** em pequenas regiões.

**Como funciona:**

Calcula-se o gradiente, divide-se a imagem em células e, em cada uma, monta-se um histograma de orientações ponderado pela magnitude. Grupos de células (blocos) são normalizados para reduzir o efeito da iluminação, e os vetores são concatenados.

**Para que serve:**

- detecção de pedestres com SVM
- entender métodos anteriores às CNNs
- tarefas com poucos dados

**Matemática:**

$$m = \sqrt{G_x^2 + G_y^2}, \qquad \theta = \text{atan2}(G_y, G_x) \bmod 180^\circ$$

M: peso do voto; θ: orientação sem sinal.

**Exemplo numérico:**

Janela 64x128, células 8x8, blocos 2x2 células com passo de uma célula e 9 faixas: 7 · 15 blocos · 36 = 3780 valores.

**Gráfico:**

![As bordas horizontais e verticais do quadrado dominam o histograma.](../img/hog.png)

*As bordas horizontais e verticais do quadrado dominam o histograma.*

**Atenção:** É sensível a rotações grandes.

Nível: intermediário
Fonte: https://scikit-image.org/docs/stable/auto_examples/features_detection/plot_hog.html
