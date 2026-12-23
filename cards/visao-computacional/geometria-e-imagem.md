# Visão computacional > Geometria e formação da imagem

## Como funciona o modelo de câmera pinhole?

**Ideia:** A luz passa por um **furo** e forma uma imagem invertida; um ponto 3D é projetado em linha reta pelo centro óptico.

**Como funciona:**

As coordenadas na imagem são proporcionais a X e Y e inversamente proporcionais à profundidade Z. Por isso objetos distantes parecem menores e retas paralelas convergem em pontos de fuga.

**Para que serve:**

- base da calibração
- reconstrução 3D
- realidade aumentada

**Matemática:**

$$x = f\,\frac{X}{Z}, \qquad y = f\,\frac{Y}{Z}$$

F: distância focal; (X, Y, Z): ponto 3D.

**Exemplo numérico:**

Uma pessoa de 1,8 m a 10 m, com f = 1000 pixels, ocupa 180 pixels; a 20 m, 90.

**Gráfico:**

![Tamanho na imagem contra a distância.](../img/pinhole.png)

*Tamanho na imagem contra a distância.*

**Atenção:** Perde-se a profundidade: todo ponto do mesmo raio cai no mesmo pixel.

Nível: básico
Fonte: Computer Vision: A Modern Approach, Forsyth e Ponce, p. 36 do PDF

## O que é uma superfície lambertiana?

**Ideia:** É uma superfície **difusa** ideal, com o mesmo brilho visto de qualquer direção.

**Como funciona:**

O brilho depende só do albedo e do ângulo entre a normal e a luz. Somando um termo especular modelam-se os reflexos brilhantes. Várias fotos com luzes diferentes permitem recuperar as normais (estéreo fotométrico).

**Para que serve:**

- estimar forma a partir de sombreado
- estéreo fotométrico
- renderização

**Matemática:**

$$I = \rho\, E \max(0,\; N \cdot S)$$

Ρ: albedo; E: intensidade da luz; N: normal unitária; S: direção da luz.

**Exemplo numérico:**

Com ρE = 200, a 0° o brilho é 200; a 60°, 100.

**Gráfico:**

![Brilho em função do ângulo de incidência.](../img/lambert.png)

*Brilho em função do ângulo de incidência.*

**Atenção:** Metais e superfícies polidas não seguem o modelo.

Nível: intermediário
Fonte: Computer Vision: A Modern Approach, Forsyth e Ponce, p. 68 do PDF

## O que é aliasing e como evitá-lo ao reduzir uma imagem?

**Ideia:** É quando detalhes finos demais para a amostragem aparecem como **padrões falsos**.

**Como funciona:**

Amostrar exige mais de duas amostras por ciclo da maior frequência presente. Antes de reduzir a imagem, aplica-se um filtro passa-baixa (gaussiano) para remover o que não cabe na nova grade.

**Para que serve:**

- redimensionamento
- pirâmides de imagem
- texturas em gráficos

**Matemática:**

$$f_s > 2 f_{\max}$$

Fs: frequência de amostragem; fmax: maior frequência do sinal (Nyquist).

**Exemplo numérico:**

Um sinal de 7 Hz amostrado a 10 Hz aparece como 3 Hz.

**Gráfico:**

![As amostras de 7 Hz coincidem com uma senoide de 3 Hz.](../img/aliasing.png)

*As amostras de 7 Hz coincidem com uma senoide de 3 Hz.*

**Atenção:** Pegar um pixel a cada dois sem suavizar é o erro comum.

Nível: intermediário
Fonte: Computer Vision: A Modern Approach, Forsyth e Ponce, p. 162 do PDF

## O que é a restrição epipolar?

**Ideia:** O correspondente de um ponto em uma imagem está sobre uma **linha** determinada na outra.

**Como funciona:**

Os dois centros ópticos e o ponto 3D definem um plano, que corta cada imagem em uma linha epipolar. A busca de correspondências passa de 2D para 1D. A matriz fundamental F resume essa geometria.

**Para que serve:**

- estéreo
- rejeitar falsas correspondências
- estimar movimento da câmera

**Matemática:**

$$p'^{\top} F\, p = 0$$

P, p': pontos correspondentes em coordenadas homogêneas; F: matriz 3x3 de posto 2.

**Exemplo numérico:**

Se l' = F p = (0, 1, −50), o correspondente está na linha y = 50.

**Atenção:** A restrição diz a linha, não o ponto. F tem 7 graus de liberdade.

**Exemplo em código:**

```python
F, mask = cv2.findFundamentalMat(p1, p2, cv2.FM_RANSAC)
```

Nível: avançado
Fonte: Computer Vision: A Modern Approach, Forsyth e Ponce, p. 231 do PDF

## Como a disparidade estéreo fornece profundidade?

**Ideia:** **Disparidade** é o deslocamento horizontal de um ponto entre duas câmeras retificadas.

**Como funciona:**

Quanto mais perto o objeto, maior a disparidade. Depois da retificação, a busca ocorre na mesma linha, por comparação de janelas ou por otimização global.

**Para que serve:**

- robôs e veículos
- mapas de profundidade
- medição

**Matemática:**

$$Z = \frac{f\,B}{d}$$

Z: profundidade; f: foco em pixels; B: distância entre câmeras; d: disparidade.

**Exemplo numérico:**

f = 700, B = 0,12 m e d = 42 pixels: Z = 2 m.

**Gráfico:**

![A precisão cai com a distância: a curva achata.](../img/disparidade.png)

*A precisão cai com a distância: a curva achata.*

**Atenção:** Regiões sem textura e oclusões não têm correspondência confiável.

Nível: intermediário
Fonte: Computer Vision: A Modern Approach, Forsyth e Ponce, p. 236 do PDF

## Como a transformada de Hough encontra retas?

**Ideia:** Cada ponto de borda **vota** em todas as retas que passam por ele.

**Como funciona:**

A reta é descrita por (ρ, θ), o que evita inclinação infinita. Os votos vão para um acumulador; picos indicam retas. Funciona com falhas e várias retas ao mesmo tempo.

**Para que serve:**

- faixas de pista
- documentos
- círculos, com outros parâmetros

**Matemática:**

$$\rho = x\cos\theta + y\sin\theta$$

Ρ: distância da reta à origem; θ: ângulo da normal.

**Exemplo numérico:**

O ponto (3, 4) vota em ρ = 3 para θ = 0° e ρ = 4 para θ = 90°.

**Gráfico:**

![Pontos colineares geram curvas que se cruzam.](../img/hough.png)

*Pontos colineares geram curvas que se cruzam.*

**Atenção:** O custo cresce muito com o número de parâmetros do modelo.

**Exemplo em código:**

```python
linhas = cv2.HoughLines(bordas, 1, np.pi / 180, 120)
```

Nível: intermediário
Fonte: Computer Vision: A Modern Approach, Forsyth e Ponce, p. 322 do PDF
