# IA > Geração de texto e Transformers

## Por que um Transformer precisa de embeddings posicionais?

**Ideia:** A atenção não enxerga a **ordem**; a posição precisa entrar nos vetores.

**Como funciona:**

Soma-se ao embedding de cada token um padrão que depende da posição. Ele pode ser aprendido, como no BERT, ou fixo com senos e cossenos, como no artigo original.

**Para que serve:**

- distinguir “cão morde homem” de “homem morde cão”
- definir o contexto máximo
- entender variantes como RoPE

**Matemática:**

$$PE_{(p,2i)} = \sin\left(\frac{p}{10000^{2i/d}}\right), \qquad PE_{(p,2i+1)} = \cos\left(\frac{p}{10000^{2i/d}}\right)$$

Versão fixa; p: posição; i: dimensão; d: tamanho do vetor.

**Exemplo numérico:**

Na posição 0, os senos valem 0 e os cossenos 1.

**Gráfico:**

![Padrão senoidal: cada linha é uma posição.](../img/posicional.png)

*Padrão senoidal: cada linha é uma posição.*

**Atenção:** Embeddings aprendidos não extrapolam além do tamanho treinado.

Nível: intermediário
Fonte: Natural Language Processing with Transformers, Tunstall, von Werra e Wolf, p. 101 do PDF

## O que faz a atenção encoder-decoder?

**Ideia:** Liga duas sequências: o **decoder pergunta** (queries) e o **encoder responde** (chaves e valores).

**Como funciona:**

Cada token sendo gerado consulta a representação da frase de entrada. No decoder há também a autoatenção com máscara, que impede olhar tokens futuros.

**Para que serve:**

- tradução
- resumo
- fala para texto

**Matemática:**

$$\text{softmax}\left(\frac{Q_{dec}K_{enc}^{\top}}{\sqrt{d_k}}\right) V_{enc}$$

Q vem do decoder; K e V vêm do encoder.

**Exemplo numérico:**

Entrada com 10 tokens e saída com 7: a matriz de atenção é 7x10.

**Atenção:** Modelos só decoder (GPT) não têm essa camada.

Nível: avançado
Fonte: Natural Language Processing with Transformers, Tunstall, von Werra e Wolf, p. 105 do PDF

## Como funciona a busca em feixe (beam search)?

**Ideia:** Em vez de ficar só com o melhor próximo token, mantém os **k melhores trechos** parciais.

**Como funciona:**

A cada passo expande todos e guarda os k de maior soma de log-probabilidades. Com k igual a 1, vira a busca gulosa.

**Para que serve:**

- tradução
- resumo
- tarefas em que a fidelidade importa

**Matemática:**

$$\text{score}(y) = \sum_{t=1}^{T} \ln P(y_t \mid y_{<t}, x)$$

Soma de log-probabilidades da sequência.

**Exemplo numérico:**

Caminho A: 0,6 · 0,3 = 0,18. Caminho B: 0,4 · 0,9 = 0,36. O guloso escolhe A; com k = 2 acha-se B.

**Atenção:** Tende a repetir texto; use penalidade de n-gramas.

**Exemplo em código:**

```python
saida = model.generate(ids, num_beams=5,
                       no_repeat_ngram_size=2)
```

Nível: intermediário
Fonte: Natural Language Processing with Transformers, Tunstall, von Werra e Wolf, p. 158 do PDF

## O que é amostragem top-p (nucleus sampling)?

**Ideia:** Sorteia o próximo token apenas entre os mais prováveis cuja **soma** chega a p.

**Como funciona:**

O conjunto se adapta: fica pequeno quando o modelo está seguro e grande quando há muitas opções. No top-k o tamanho é fixo.

**Para que serve:**

- texto criativo
- conversas
- evitar tokens absurdos

**Matemática:**

$$V_p = \min \left\{ V : \sum_{i \in V} p_i \ge p \right\}$$

Tokens em ordem decrescente de probabilidade.

**Exemplo numérico:**

Probabilidades 0,5, 0,3, 0,15 e 0,05 com p = 0,9: ficam os três primeiros.

**Gráfico:**

![Probabilidade acumulada e o corte p = 0,9.](../img/topp.png)

*Probabilidade acumulada e o corte p = 0,9.*

**Atenção:** Temperatura e top-p interagem; ajuste um de cada vez.

Nível: intermediário
Fonte: Natural Language Processing with Transformers, Tunstall, von Werra e Wolf, p. 160 do PDF

## O que mede a métrica ROUGE?

**Ideia:** Mede a **sobreposição** de palavras entre um resumo gerado e um de referência.

**Como funciona:**

ROUGE-1 usa palavras, ROUGE-2 pares de palavras e ROUGE-L a maior subsequência comum. Tem foco em recall: quanto da referência apareceu.

**Para que serve:**

- avaliar resumos
- comparar modelos
- acompanhar treino

**Matemática:**

$$R_1 = \frac{\text{unigramas em comum}}{\text{unigramas na referência}}$$

Recall do ROUGE-1.

**Exemplo numérico:**

Referência “o gato está no tapete” e resumo “o gato no tapete”: 4/5 = 0,8.

**Atenção:** Não mede sentido nem veracidade; sinônimos contam como erro.

Nível: intermediário
Fonte: Natural Language Processing with Transformers, Tunstall, von Werra e Wolf, p. 179 do PDF

## O que é destilação de conhecimento?

**Ideia:** Um modelo pequeno (**aluno**) aprende a imitar um grande (**professor**).

**Como funciona:**

Além do rótulo correto, o aluno copia a distribuição de probabilidades do professor, suavizada por uma temperatura. Ela mostra quais classes erradas são parecidas.

**Para que serve:**

- reduzir latência
- rodar em dispositivos menores
- DistilBERT

**Matemática:**

$$L = \alpha\, L_{CE} + (1-\alpha)\, T^2\, D_{KL}(p^{\,prof}_T \,\Vert\, p^{\,aluno}_T)$$

T: temperatura; KL: divergência entre distribuições.

**Exemplo numérico:**

Logits (4, 2) com T = 1 dão (0,88, 0,12); com T = 4, (0,62, 0,38).

**Atenção:** O aluno herda erros e vieses do professor.

Nível: avançado
Fonte: Natural Language Processing with Transformers, Tunstall, von Werra e Wolf, p. 247 do PDF
