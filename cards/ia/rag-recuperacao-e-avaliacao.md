# IA > RAG: recuperação e avaliação

## O que é chunking e por que o tamanho importa?

**Ideia:** Divide documentos em **trechos** que serão indexados e recuperados.

**Como funciona:**

Trechos grandes misturam assuntos e diluem o embedding; pequenos perdem contexto. A sobreposição evita cortar uma ideia na fronteira.

**Para que serve:**

- indexação
- controlar custo de contexto
- melhorar a precisão da busca

**Matemática:**

$$n \approx \left\lceil \frac{L - o}{c - o} \right\rceil$$

L: tamanho do documento; c: tamanho do trecho; o: sobreposição.

**Exemplo numérico:**

L = 1000, c = 300 e o = 50: 4 trechos.

**Atenção:** Divida respeitando parágrafos e títulos, não só a contagem de caracteres.

**Exemplo em código:**

```python
s = RecursiveCharacterTextSplitter(chunk_size=300, chunk_overlap=50)
partes = s.split_text(texto)
```

Nível: intermediário
Fonte: Unlocking Data with Generative AI and RAG, Keith Bourne, p. 84 do PDF

## O que é o índice HNSW?

**Ideia:** Um **grafo em camadas** para busca aproximada de vizinhos mais próximos.

**Como funciona:**

As camadas de cima têm poucos nós e saltos longos; as de baixo, todos. A busca desce aproximando-se do alvo, sem comparar com tudo.

**Para que serve:**

- bancos vetoriais
- busca semântica em milhões de itens
- recomendação

**Matemática:**

$$O(N d) \;\text{(exaustiva)} \quad \text{vs.} \quad \approx O(\log N)\ \text{comparações (HNSW)}$$

N: vetores; d: dimensão.

**Exemplo numérico:**

Com 1 milhão de vetores, a busca exata faz 1 milhão de comparações; o HNSW, tipicamente centenas ou poucos milhares.

**Atenção:** É aproximado: ajuste os parâmetros para trocar velocidade por recall. Usa bastante memória.

Nível: avançado
Fonte: Unlocking Data with Generative AI and RAG, Keith Bourne, p. 179 do PDF

## Como a Reciprocal Rank Fusion combina buscas?

**Ideia:** Junta rankings usando só a **posição** de cada documento, não as notas.

**Como funciona:**

Cada lista contribui com o inverso da posição mais uma constante; somam-se as contribuições. Isso permite unir busca densa e esparsa, cujas notas têm escalas diferentes.

**Para que serve:**

- busca híbrida
- combinar vários recuperadores
- evitar normalizar notas

**Matemática:**

$$RRF(d) = \sum_{r} \frac{1}{k + \text{rank}_r(d)}$$

K: constante (60 é comum); rank: posição no ranking r.

**Exemplo numérico:**

Primeiro em uma busca e terceiro em outra: 1/61 + 1/63 ≈ 0,0323.

**Atenção:** Ignora o quanto o primeiro é melhor que o segundo.

Nível: intermediário
Fonte: Unlocking Data with Generative AI and RAG, Keith Bourne, p. 163 do PDF

## O que é o BM25?

**Ideia:** Uma função de ranking por **termos**, evolução do TF-IDF.

**Como funciona:**

Termos raros valem mais; repetições têm retorno decrescente; documentos longos são penalizados.

**Para que serve:**

- busca por nomes e códigos
- parte esparsa da busca híbrida
- linha de base

**Matemática:**

$$\sum_{t \in q} IDF(t)\,\frac{f(t,d)\,(k_1+1)}{f(t,d) + k_1\left(1 - b + b\,\frac{|d|}{avgdl}\right)}$$

F: frequência do termo; |d|: tamanho; avgdl: tamanho médio; k1, b: ajustes.

**Exemplo numérico:**

Com k1 = 1,2 e documento de tamanho médio, ir de 1 para 10 ocorrências leva o fator de 1,0 a só 1,96.

**Gráfico:**

![O ganho por repetição satura.](../img/bm25.png)

*O ganho por repetição satura.*

**Atenção:** Não entende sinônimos.

Nível: intermediário
Fonte: Unlocking Data with Generative AI and RAG, Keith Bourne, p. 223 do PDF

## O que mede a faithfulness na avaliação de um RAG?

**Ideia:** Se as afirmações da resposta têm **apoio no contexto** recuperado.

**Como funciona:**

A resposta é quebrada em afirmações e cada uma é verificada. O ragas também mede relevância da resposta e precisão e recall do contexto.

**Para que serve:**

- detectar alucinações
- comparar versões
- testes automáticos

**Matemática:**

$$F = \frac{\text{afirmações apoiadas}}{\text{total de afirmações}}$$

Valor entre 0 e 1.

**Exemplo numérico:**

3 de 4 afirmações apoiadas: 0,75.

**Atenção:** Uma resposta fiel a um contexto errado continua errada. O avaliador também é um modelo.

Nível: intermediário
Fonte: Unlocking Data with Generative AI and RAG, Keith Bourne, p. 200 do PDF

## O que é prompt injection?

**Ideia:** Texto que tenta **substituir as instruções** do sistema.

**Como funciona:**

Pode vir direto do usuário ou escondido em documentos recuperados. O modelo não separa com segurança instrução de dado.

**Para que serve:**

- modelar ameaças
- filtrar entradas e saídas
- limitar permissões de ferramentas

**Atenção:** Nenhum prompt resolve sozinho; não dê ao modelo acesso que o usuário não teria.

Nível: intermediário
Fonte: Unlocking Data with Generative AI and RAG, Keith Bourne, p. 102 do PDF
