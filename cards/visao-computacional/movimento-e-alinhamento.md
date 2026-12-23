# Visão computacional > Movimento e alinhamento

## O que é a restrição de fluxo óptico?

**Ideia:** **Fluxo óptico** é o movimento aparente dos pixels entre quadros. A restrição supõe que o brilho de um ponto não muda.

**Como funciona:**

Linearizando essa hipótese, obtém-se uma equação por pixel com duas incógnitas (u, v). Falta informação: só se mede o movimento na direção do gradiente (problema da abertura). Lucas-Kanade junta os pixels de uma janela e resolve por mínimos quadrados; Horn-Schunck impõe suavidade.

**Para que serve:**

- rastreamento
- estabilização de vídeo
- compressão e interpolação de quadros

**Matemática:**

$$I_x u + I_y v + I_t = 0$$

Ix, Iy: derivadas espaciais; It: derivada temporal; (u, v): velocidade.

**Exemplo numérico:**

Com Ix = 2, Iy = 0 e It = −4, u = 2 pixels por quadro, e v fica indeterminado.

**Gráfico:**

![Campo de movimento de uma rotação (ilustrativo).](../img/fluxo.png)

*Campo de movimento de uma rotação (ilustrativo).*

**Atenção:** Falha em regiões lisas, com mudança de luz e em movimentos grandes (use pirâmides).

Nível: avançado
Fonte: Computer Vision: Algorithms and Applications, 2ª ed., Richard Szeliski, p. 593 do PDF

## O que é uma homografia e quando ela alinha duas imagens?

**Ideia:** É uma transformação projetiva **3x3** que leva pontos de um plano de imagem a outro.

**Como funciona:**

Vale quando a cena é um plano ou quando a câmera só gira em torno do centro óptico. Tem 8 graus de liberdade, então 4 pares de pontos bastam; com mais pares e outliers, usa-se RANSAC.

**Para que serve:**

- panoramas
- retificar documentos fotografados
- realidade aumentada em planos

**Matemática:**

$$\tilde{x}' \sim H\tilde{x}, \qquad x' = \frac{h_{00}x + h_{01}y + h_{02}}{h_{20}x + h_{21}y + h_{22}}$$

Coordenadas homogêneas; ∼ indica igualdade a menos de escala.

**Exemplo numérico:**

Se H só translada 10 pixels em x, o ponto (5, 7) vai para (15, 7).

**Gráfico:**

![Um quadrado transformado por uma homografia.](../img/homografia.png)

*Um quadrado transformado por uma homografia.*

**Atenção:** Com translação da câmera e cena 3D aparece paralaxe, e nenhuma homografia alinha tudo.

**Exemplo em código:**

```python
H, _ = cv2.findHomography(p1, p2, cv2.RANSAC)
saida = cv2.warpPerspective(img, H, (larg, alt))
```

Nível: intermediário
Fonte: Computer Vision: Algorithms and Applications, 2ª ed., Richard Szeliski, p. 88 do PDF

## O que é uma pirâmide Laplaciana?

**Ideia:** Decompõe a imagem em **faixas de detalhe** de várias escalas mais uma versão pequena e borrada.

**Como funciona:**

Primeiro cria-se a pirâmide gaussiana, suavizando e reduzindo. Cada nível Laplaciano é a diferença entre um nível e o seguinte ampliado. Somando tudo de volta, recupera-se a imagem original.

**Para que serve:**

- fusão de imagens sem emendas
- compressão
- processamento multiescala

**Matemática:**

$$L_i = G_i - \text{up}(G_{i+1})$$

G: níveis gaussianos; up: ampliação com interpolação.

**Exemplo numérico:**

Onde um nível tem valor 120 e o nível inferior ampliado dá 112, o detalhe guardado é 8.

**Gráfico:**

![Três níveis de detalhe e a base de uma imagem simples.](../img/piramide.png)

*Três níveis de detalhe e a base de uma imagem simples.*

**Atenção:** O Laplaciano tem valores negativos; não guarde em uint8 sem deslocar.

Nível: intermediário
Fonte: Computer Vision: Algorithms and Applications, 2ª ed., Richard Szeliski, p. 183 do PDF

## O que diz o teorema da convolução?

**Ideia:** Convolver no espaço equivale a **multiplicar no domínio da frequência**.

**Como funciona:**

A transformada de Fourier descreve a imagem como soma de senoides. Um filtro passa-baixa atenua frequências altas; um passa-alta, as baixas. Com a FFT, kernels grandes ficam mais baratos.

**Para que serve:**

- entender o que um filtro faz
- filtragem com kernels grandes
- remover ruído periódico

**Matemática:**

$$\mathcal{F}\{f * h\} = \mathcal{F}\{f\}\cdot\mathcal{F}\{h\}$$

F: transformada de Fourier; f: imagem; h: filtro.

**Exemplo numérico:**

Convolução direta de N pixels com kernel K custa N·K; via FFT, da ordem de N log N, sem depender de K.

**Gráfico:**

![Um sinal ruidoso e o seu espectro.](../img/fourier.png)

*Um sinal ruidoso e o seu espectro.*

**Atenção:** A FFT assume sinal periódico, então é preciso padding para evitar artefatos nas bordas.

Nível: avançado
Fonte: Computer Vision: Algorithms and Applications, 2ª ed., Richard Szeliski, p. 169 do PDF

## O que é bundle adjustment?

**Ideia:** Refina ao mesmo tempo as **câmeras** e os **pontos 3D** de uma reconstrução.

**Como funciona:**

Minimiza a soma dos erros de reprojeção em todas as imagens por mínimos quadrados não lineares (Levenberg-Marquardt). A matriz do problema é esparsa, pois cada observação envolve uma câmera e um ponto.

**Para que serve:**

- structure from motion
- SLAM
- fotogrametria

**Matemática:**

$$E = \sum_{i,j} \rho\left(\lVert \pi(C_j, X_i) - x_{ij} \rVert^2\right)$$

Π: projeção; Cj: câmera; Xi: ponto 3D; xij: observação; ρ: perda robusta.

**Exemplo numérico:**

Com 100 câmeras (9 parâmetros) e 10.000 pontos há 900 + 30.000 = 30.900 incógnitas.

**Atenção:** Precisa de boa inicialização; correspondências erradas exigem perdas robustas.

Nível: avançado
Fonte: Computer Vision: Algorithms and Applications, 2ª ed., Richard Szeliski, p. 993 do PDF

## Como se cria uma imagem HDR a partir de várias exposições?

**Ideia:** Combina fotos com **tempos de exposição** diferentes para cobrir uma faixa de brilho maior que a do sensor.

**Como funciona:**

Cada foto informa bem algumas regiões. Depois de linearizar a resposta da câmera, estima-se a radiância dividindo o valor pelo tempo e fazendo uma média que dá pouco peso a pixels estourados ou escuros demais. O tone mapping leva o resultado à tela.

**Para que serve:**

- cenas com janelas e interiores
- fotografia de celular
- iluminação em computação gráfica

**Matemática:**

$$\hat{E} = \frac{\sum_k w(z_k)\, z_k / \Delta t_k}{\sum_k w(z_k)}$$

Z: valor linearizado; Δt: tempo de exposição; w: peso de confiança.

**Exemplo numérico:**

Valores 40 em 1/100 s e 160 em 1/25 s dão a mesma radiância: 4000.

**Gráfico:**

![Cada exposição satura em um ponto diferente.](../img/hdr.png)

*Cada exposição satura em um ponto diferente.*

**Atenção:** Objetos em movimento geram fantasmas; é preciso alinhar as fotos.

Nível: intermediário
Fonte: Computer Vision: Algorithms and Applications, 2ª ed., Richard Szeliski, p. 647 do PDF
