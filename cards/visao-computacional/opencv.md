# Visão computacional > OpenCV

## Como ler, converter e salvar uma imagem com OpenCV?

**Ideia:** imread carrega como array NumPy, cvtColor converte e imwrite grava no formato da extensão.

**Para que serve:**

- preparar dados
- scripts em lote
- pré-processamento

**Atenção:** imread devolve None se falhar, sem lançar exceção.

**Exemplo:**

```python
img = cv2.imread("foto.jpg")
if img is None:
    raise FileNotFoundError("foto.jpg")
cv2.imwrite("foto.png", img)
```

Nível: básico
Fonte: https://docs.opencv.org/4.x/db/deb/tutorial_display_image.html

## Como capturar vídeo da câmera com OpenCV?

**Ideia:** VideoCapture entrega um quadro por vez; o laço processa e exibe cada um.

**Para que serve:**

- protótipos em tempo real
- detecção ao vivo
- gravar amostras

**Atenção:** Libere a câmera com release ao terminar.

**Exemplo:**

```python
cap = cv2.VideoCapture(0)
ok, quadro = cap.read()
while ok and cv2.waitKey(1) != ord("q"):
    cv2.imshow("cam", quadro)
    ok, quadro = cap.read()
cap.release()
```

Nível: básico
Fonte: https://docs.opencv.org/4.x/dd/d43/tutorial_py_video_display.html

## Como redimensionar uma imagem e que interpolação usar?

**Ideia:** Ao mudar o tamanho, os novos pixels caem entre os antigos, e a **interpolação** decide que valor eles recebem.

**Como funciona:**

Vizinho mais próximo copia o pixel mais perto e não inventa valores novos, por isso serve para máscaras de classes. Bilinear faz média ponderada de 4 vizinhos. Bicúbica usa 16 e fica mais suave. Para reduzir, INTER_AREA faz a média da área e evita serrilhado.

**Para que serve:**

- INTER_AREA para reduzir
- INTER_LINEAR ou CUBIC para ampliar
- INTER_NEAREST em máscaras de classes

**Matemática:**

$$f(x,y) \approx (1-a)(1-b)f_{00} + a(1-b)f_{10} + (1-a)b\,f_{01} + ab\,f_{11}$$

A, b: distâncias fracionárias em x e y; f: os 4 pixels vizinhos.

**Exemplo numérico:**

No centro de quatro pixels 10, 20, 30 e 40 (a = b = 0,5), o valor bilinear é 25.

**Gráfico:**

![Uma imagem 3x3 ampliada com três métodos.](../img/interpolacao.png)

*Uma imagem 3x3 ampliada com três métodos.*

**Atenção:** resize recebe (largura, altura), o inverso de shape.

**Exemplo em código:**

```python
menor = cv2.resize(img, (320, 240),
                   interpolation=cv2.INTER_AREA)
```

Nível: básico
Fonte: https://docs.opencv.org/4.x/da/d6e/tutorial_py_geometric_transformations.html

## Como encontrar contornos?

**Ideia:** findContours extrai as fronteiras de regiões em uma imagem binária.

**Para que serve:**

- contar objetos
- medir área e perímetro
- recortar por caixa delimitadora

**Atenção:** O objeto deve estar branco sobre fundo preto.

**Exemplo:**

```python
contornos, _ = cv2.findContours(
    mascara, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
caixas = [cv2.boundingRect(c) for c in contornos]
```

Nível: intermediário
Fonte: https://docs.opencv.org/4.x/d4/d73/tutorial_py_contours_begin.html

## O que é calibração de câmera?

**Ideia:** Estima os parâmetros que ligam um ponto 3D ao pixel: os **intrínsecos** (foco e centro) e a **distorção** da lente.

**Como funciona:**

Fotografa-se um tabuleiro em várias posições; como a geometria do padrão é conhecida, um otimizador encontra os parâmetros que minimizam o erro de reprojeção. A rotação e a translação de cada foto são os parâmetros extrínsecos.

**Para que serve:**

- corrigir distorção
- medir em 3D
- realidade aumentada

**Matemática:**

$$u = f_x \frac{X}{Z} + c_x, \qquad v = f_y \frac{Y}{Z} + c_y$$

(X, Y, Z): ponto no referencial da câmera; f: foco em pixels; c: centro óptico.

$$x_d = x\,(1 + k_1 r^2 + k_2 r^4), \qquad r^2 = x^2 + y^2$$

Distorção radial nas coordenadas normalizadas x e y.

**Exemplo numérico:**

Com fx = 800, cx = 320, X = 0,5 m e Z = 2 m: u = 800 · 0,25 + 320 = 520.

**Gráfico:**

![Efeito do coeficiente radial k1 sobre uma grade.](../img/distorcao.png)

*Efeito do coeficiente radial k1 sobre uma grade.*

**Atenção:** Use várias posições e ângulos, cobrindo as bordas da imagem.

**Exemplo em código:**

```python
corrigida = cv2.undistort(img, matriz, distorcao)
```

Nível: avançado
Fonte: https://docs.opencv.org/4.x/dc/dbb/tutorial_py_calibration.html
