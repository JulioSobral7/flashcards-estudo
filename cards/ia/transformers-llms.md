# IA > Transformers e LLMs

## O que é um Transformer?

**Ideia:** É uma arquitetura baseada em atenção, que processa os elementos da sequência em paralelo em vez de um por um.

**Para que serve:**

- modelos de linguagem
- tradução
- visão (Vision Transformers)

**Atenção:** Como a atenção não considera a ordem, é preciso informar a posição.

Nível: intermediário
Fonte: https://arxiv.org/abs/1706.03762

## Como funciona a self-attention?

**Ideia:** Cada token monta sua nova representação como uma **média ponderada** das informações dos tokens da sequência.

**Como funciona:**

De cada vetor de entrada saem três projeções aprendidas: consulta Q (o que procuro), chave K (o que ofereço) e valor V (o conteúdo). O produto de consultas e chaves mede a afinidade; o softmax vira pesos; os pesos combinam os valores.

A divisão pela raiz da dimensão evita que produtos grandes saturem o softmax. Várias cabeças em paralelo captam relações diferentes, e modelos geradores usam máscara para não olhar o futuro.

**Para que serve:**

- relacionar palavras distantes
- resolver referências
- entender o custo com o tamanho do contexto

**Matemática:**

$$Q = XW_Q, \qquad K = XW_K, \qquad V = XW_V$$

X: vetores dos tokens; W: matrizes aprendidas.

$$\text{Atenção}(Q, K, V) = \text{softmax}\left(\frac{QK^\top}{\sqrt{d_k}}\right) V$$

Dk: dimensão das chaves.

**Exemplo numérico:**

Com dk = 4 e produtos (4, 2): dividindo por 2 temos (2, 1), e o softmax dá pesos 0,73 e 0,27.

**Gráfico:**

![Cada linha mostra quanto um token presta atenção nos outros (valores ilustrativos).](../img/atencao.png)

*Cada linha mostra quanto um token presta atenção nos outros (valores ilustrativos).*

**Atenção:** O custo cresce com o quadrado do comprimento da sequência.

Nível: avançado
Fonte: https://d2l.ai/chapter_attention-mechanisms-and-transformers/self-attention-and-positional-encoding.html

## O que é um token?

**Ideia:** É a unidade que o modelo processa: uma palavra, parte dela ou um símbolo.

**Para que serve:**

- medir o tamanho do contexto
- estimar custo de API
- entender erros com letras e números

**Atenção:** A contagem varia de um modelo para outro.

Nível: básico
Fonte: https://huggingface.co/docs/transformers/tokenizer_summary

## O que são embeddings?

**Ideia:** São vetores numéricos densos que representam itens de forma que **semelhança de significado** vire proximidade no espaço.

**Como funciona:**

Os vetores são aprendidos: palavras ou frases usadas em contextos parecidos acabam próximas. A semelhança costuma ser medida pelo cosseno do ângulo, que ignora o tamanho dos vetores. Numa busca semântica, compara-se o vetor da pergunta com os vetores dos documentos.

**Para que serve:**

- busca semântica
- recomendação
- agrupamento de textos

**Matemática:**

$$\cos(a, b) = \frac{a \cdot b}{\lVert a \rVert \, \lVert b \rVert}$$

A·b: produto escalar; ‖a‖: comprimento do vetor.

**Exemplo numérico:**

Para a = (3, 4) e b = (4, 3): 24 / (5 · 5) = 0,96, vetores muito parecidos.

**Gráfico:**

![Vetores com direções parecidas representam significados parecidos.](../img/cosseno.png)

*Vetores com direções parecidas representam significados parecidos.*

**Atenção:** Só compare vetores gerados pelo mesmo modelo. Embeddings reais têm centenas ou milhares de dimensões.

**Exemplo em código:**

```python
import numpy as np
def cosseno(a, b):
    return a @ b / (np.linalg.norm(a) * np.linalg.norm(b))
```

Nível: básico
Fonte: https://d2l.ai/chapter_natural-language-processing-pretraining/word2vec.html

## O que é uma alucinação em um LLM?

**Ideia:** É uma resposta plausível, mas falsa ou sem apoio nas fontes. O modelo gera o que é provável, não o que foi verificado.

**Para que serve:**

- conferir fatos e citações
- fornecer documentos no contexto
- permitir que o modelo diga que não sabe

**Atenção:** Texto confiante não é sinal de acerto.

Nível: básico
Fonte: https://arxiv.org/abs/2311.05232

## O que é RAG (geração aumentada por recuperação)?

**Ideia:** Antes de responder, o sistema busca trechos relevantes e os coloca no contexto do modelo.

**Para que serve:**

- responder sobre documentos próprios
- informação atualizada
- citar fontes

**Atenção:** Se a busca trouxer o trecho errado, a resposta também erra.

Nível: intermediário
Fonte: https://arxiv.org/abs/2005.11401

## Qual a diferença entre prompt engineering, RAG e fine-tuning?

**Ideia:** Prompt muda as instruções; RAG acrescenta informação no momento da pergunta; fine-tuning altera os pesos com exemplos.

**Para que serve:**

- começar pelo prompt
- RAG para conhecimento que muda
- fine-tuning para estilo ou tarefa específica

**Atenção:** Fine-tuning não é um bom meio de manter fatos atualizados.

Nível: intermediário
Fonte: https://huggingface.co/docs/transformers/training
