# Visão computacional > Modelos modernos

## O que são anchor boxes?

**Ideia:** São caixas de **referência**, com várias escalas e proporções, espalhadas pela imagem.

**Como funciona:**

A rede não prevê a caixa do zero: classifica cada âncora e prevê pequenos ajustes de posição e tamanho. Âncoras com IoU alta com um objeto viram exemplos positivos.

**Para que serve:**

- Faster R-CNN
- SSD
- versões do YOLO

**Matemática:**

$$t_x = \frac{x - x_a}{w_a}, \qquad t_w = \ln\frac{w}{w_a}$$

(x, w): caixa real; (xa, wa): âncora; t: ajuste que a rede aprende.

**Exemplo numérico:**

Âncora centrada em 100 com largura 50 e objeto em 110 com largura 100: tx = 0,2 e tw ≈ 0,69.

**Atenção:** Escalas e proporções são hiperparâmetros; detectores anchor-free dispensam isso.

Nível: intermediário
Fonte: Modern Computer Vision with PyTorch, 2ª ed., Ayyadevara e Reddy, p. 299 do PDF

## O que é um autoencoder?

**Ideia:** Uma rede que comprime a entrada em um **código pequeno** e tenta reconstruí-la.

**Como funciona:**

O codificador reduz a dimensão e o decodificador a restaura. Como o gargalo não permite copiar tudo, a rede aprende o que é mais importante, sem rótulos.

**Para que serve:**

- redução de dimensão
- remover ruído
- detectar anomalias pelo erro de reconstrução

**Matemática:**

$$L = \lVert x - D(E(x)) \rVert^2$$

E: codificador; D: decodificador; x: entrada.

**Exemplo numérico:**

Uma imagem 28x28 (784 valores) em um código de 32 é uma compressão de 24,5 vezes.

**Atenção:** O espaço latente comum não é bom para gerar amostras novas; para isso existe o VAE.

Nível: intermediário
Fonte: Modern Computer Vision with PyTorch, 2ª ed., Ayyadevara e Reddy, p. 431 do PDF

## Como funciona uma GAN?

**Ideia:** Duas redes competem: o **gerador** cria imagens falsas e o **discriminador** tenta separá-las das reais.

**Como funciona:**

Alternam-se os passos de treino. O gerador melhora recebendo o gradiente do discriminador. O equilíbrio é delicado.

**Para que serve:**

- geração de imagens
- super-resolução
- tradução de imagem para imagem

**Matemática:**

$$\min_G \max_D\; E_x[\ln D(x)] + E_z[\ln(1 - D(G(z)))]$$

D: probabilidade de ser real; G: gerador; z: ruído.

**Exemplo numérico:**

Se o discriminador responde 0,5 a tudo, não distingue mais reais de falsas.

**Atenção:** Colapso de modos: o gerador passa a produzir pouca variedade.

Nível: avançado
Fonte: Modern Computer Vision with PyTorch, 2ª ed., Ayyadevara e Reddy, p. 471 do PDF

## O que é neural style transfer?

**Ideia:** Gera uma imagem com o **conteúdo** de uma foto e o **estilo** de outra.

**Como funciona:**

Usa uma CNN pré-treinada congelada e otimiza os pixels da imagem gerada. O conteúdo é comparado pelas ativações; o estilo, pelas correlações entre canais (matriz de Gram).

**Para que serve:**

- filtros artísticos
- aumento de dados
- entender o que as camadas captam

**Matemática:**

$$G_{ij} = \sum_k F_{ik}F_{jk}, \qquad L = \alpha L_{\text{conteúdo}} + \beta L_{\text{estilo}}$$

F: mapas de ativação; G: matriz de Gram; α, β: pesos.

**Exemplo numérico:**

Com 64 canais, a matriz de Gram é 64x64, independente do tamanho da imagem.

**Atenção:** A versão por otimização é lenta; redes feed-forward fazem em um passo.

Nível: intermediário
Fonte: Modern Computer Vision with PyTorch, 2ª ed., Ayyadevara e Reddy, p. 449 do PDF

## Como o Vision Transformer processa uma imagem?

**Ideia:** Divide a imagem em **patches** e os trata como tokens de um Transformer.

**Como funciona:**

Cada patch é achatado e projetado em um vetor; somam-se embeddings de posição e um token de classificação. A atenção relaciona regiões distantes desde a primeira camada.

**Para que serve:**

- classificação
- backbone de modelos multimodais
- OCR e documentos

**Matemática:**

$$N = \frac{H\,W}{P^2}$$

N: número de patches; H, W: dimensões; P: lado do patch.

**Exemplo numérico:**

Imagem 224x224 com patches 16x16: 196 patches, cada um com 768 valores.

**Gráfico:**

![Uma imagem dividida em patches.](../img/patches.png)

*Uma imagem dividida em patches.*

**Atenção:** Com poucos dados costuma perder para CNNs; rende bem com pré-treino grande.

Nível: intermediário
Fonte: Modern Computer Vision with PyTorch, 2ª ed., Ayyadevara e Reddy, p. 586 do PDF

## O que são class activation maps (CAM)?

**Ideia:** Mapas de calor que mostram **quais regiões** pesaram na decisão de uma CNN.

**Como funciona:**

Combinam os mapas da última camada convolucional com pesos ligados à classe. No Grad-CAM os pesos vêm do gradiente da pontuação em relação a cada mapa.

**Para que serve:**

- depurar modelos
- descobrir atalhos espúrios
- explicar resultados

**Matemática:**

$$M_c = \text{ReLU}\left(\sum_k \alpha_k^c A^k\right)$$

A: mapas de ativação; α: importância do mapa k para a classe c.

**Exemplo numérico:**

Um classificador de “lobo” que acende a neve aprendeu o fundo, não o animal.

**Atenção:** O mapa tem baixa resolução e não prova causalidade.

Nível: intermediário
Fonte: Modern Computer Vision with PyTorch, 2ª ed., Ayyadevara e Reddy, p. 234 do PDF
