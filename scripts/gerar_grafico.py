"""Gera o gráfico do card de convolução.

Requisitos: pip install numpy opencv-python-headless matplotlib
"""
from pathlib import Path

import cv2
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

SAIDA = Path(__file__).resolve().parent.parent / "docs" / "img" / "convolucao.png"

# imagem de teste: formas simples com ruído, para o efeito dos filtros aparecer
img = np.full((96, 96), 50, np.uint8)
cv2.rectangle(img, (12, 12), (52, 52), 200, -1)
cv2.circle(img, (64, 64), 22, 140, -1)
ruido = np.random.default_rng(42).normal(0, 18, img.shape)
img = np.clip(img + ruido, 0, 255).astype(np.uint8)

media = np.ones((3, 3), np.float32) / 9
bordas = np.array([[0, 1, 0], [1, -4, 1], [0, 1, 0]], np.float32)

paineis = [
    ("Original (com ruído)", img),
    ("Média 3x3: borra", cv2.filter2D(img, -1, media)),
    # as bordas são calculadas sobre a imagem suavizada, para o ruído não dominar
    ("Gaussiano + Laplaciano: bordas",
     np.abs(cv2.filter2D(cv2.GaussianBlur(img, (5, 5), 0), cv2.CV_32F, bordas))),
]

fig, eixos = plt.subplots(1, 3, figsize=(10, 3.6))
for eixo, (titulo, dados) in zip(eixos, paineis):
    eixo.imshow(dados, cmap="gray", vmin=0, vmax=255 if dados.dtype == np.uint8 else dados.max())
    eixo.set_title(titulo)
    eixo.axis("off")
fig.tight_layout()
fig.savefig(SAIDA, dpi=150)
print("salvo em", SAIDA)
