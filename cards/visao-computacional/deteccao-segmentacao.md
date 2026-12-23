# Visão computacional > Detecção e segmentação

## Qual a diferença entre classificação, detecção e segmentação?

**Ideia:** Classificação rotula a imagem; detecção localiza objetos com caixas; segmentação rotula cada pixel.

**Para que serve:**

- escolher a tarefa certa
- estimar o custo de anotação
- definir a métrica

**Atenção:** Segmentação por instância separa objetos da mesma classe.

Nível: básico
Fonte: https://d2l.ai/chapter_computer-vision/semantic-segmentation-and-dataset.html

## O que é IoU (interseção sobre união)?

**Ideia:** Mede quanto a região prevista **coincide** com a real: área comum dividida pela área total coberta.

**Como funciona:**

Vale 0 quando não há sobreposição e 1 quando as regiões são idênticas. Em detecção, define se uma previsão conta como acerto (por exemplo, IoU de pelo menos 0,5); a métrica mAP costuma ser calculada em um ou vários desses limiares.

**Para que serve:**

- decidir se uma detecção acertou
- avaliar segmentação
- base da supressão de não máximos

**Matemática:**

$$IoU = \frac{|A \cap B|}{|A \cup B|} = \frac{|A \cap B|}{|A| + |B| - |A \cap B|}$$

A: região prevista; B: região real.

**Exemplo numérico:**

Interseção 9, áreas 16 e 16: IoU = 9/23 ≈ 0,39, abaixo do limiar de 0,5.

**Gráfico:**

![Duas caixas 4x4 deslocadas de 1 em cada eixo.](../img/iou.png)

*Duas caixas 4x4 deslocadas de 1 em cada eixo.*

**Atenção:** Caixas sem sobreposição dão 0 qualquer que seja a distância; perdas como GIoU tratam disso.

Nível: básico
Fonte: https://d2l.ai/chapter_computer-vision/anchor.html

## O que faz a supressão de não máximos (NMS)?

**Ideia:** Remove detecções **duplicadas** do mesmo objeto.

**Como funciona:**

Ordena as caixas pela confiança, aceita a primeira, descarta as restantes cuja IoU com ela passa do limiar e repete com o que sobrou. Normalmente é aplicada separadamente por classe.

**Para que serve:**

- limpar saídas de detectores
- evitar contagem duplicada
- ajustar o limiar de IoU

**Matemática:**

$$\text{descartar } b_i \text{ se } IoU(b_i, b_{\max}) > t$$

Bmax: caixa aceita de maior confiança; t: limiar.

**Exemplo numérico:**

Confianças 0,9, 0,75 e 0,6 sobre o mesmo objeto e t = 0,5: fica só a de 0,9, se as outras tiverem IoU alta com ela.

**Gráfico:**

![Das três caixas sobrepostas sobra a de maior confiança.](../img/nms.png)

*Das três caixas sobrepostas sobra a de maior confiança.*

**Atenção:** Limiar baixo demais pode apagar objetos próximos de verdade; Soft-NMS reduz a nota em vez de remover.

**Exemplo em código:**

```python
from torchvision.ops import nms
manter = nms(caixas, notas, iou_threshold=0.5)
```

Nível: intermediário
Fonte: https://d2l.ai/chapter_computer-vision/anchor.html

## Qual a diferença entre detectores de um e de dois estágios?

**Ideia:** Os de dois estágios (Faster R-CNN) propõem regiões e depois classificam. Os de um estágio (YOLO, SSD) preveem tudo de uma vez.

**Para que serve:**

- um estágio para tempo real
- dois estágios quando a precisão pesa mais
- comparar nos próprios dados

**Atenção:** A diferença de precisão entre eles diminuiu nos modelos recentes.

Nível: intermediário
Fonte: https://d2l.ai/chapter_computer-vision/rcnn.html

## O que é a arquitetura U-Net?

**Ideia:** Um codificador reduz a resolução e um decodificador a recupera, com atalhos que levam detalhes de um lado ao outro.

**Para que serve:**

- imagens médicas
- segmentação semântica
- poucos dados anotados

**Atenção:** Os atalhos concatenam mapas, diferente da soma da ResNet.

Nível: intermediário
Fonte: https://arxiv.org/abs/1505.04597
