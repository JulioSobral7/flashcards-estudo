## O que é uma convolução em uma imagem e para que serve?

É deslizar uma pequena matriz (kernel) sobre a imagem: cada pixel de saída é a soma ponderada dos vizinhos pelos valores do kernel.
Conforme os pesos, o filtro borra, realça ou detecta bordas. Nas CNNs, os pesos são aprendidos no treinamento.

```python
import cv2
import numpy as np

img = cv2.imread("foto.jpg", cv2.IMREAD_GRAYSCALE)
kernel = np.ones((3, 3), np.float32) / 9   # média 3x3: borra a imagem
saida = cv2.filter2D(img, -1, kernel)      # calcula correlação; igual à convolução se o kernel for simétrico
```

Nível: básico
Fonte: https://docs.opencv.org/4.x/d4/d13/tutorial_py_filtering.html
