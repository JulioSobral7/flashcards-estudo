# IA > Arquiteturas de RAG

## Qual a diferença entre RAG ingênuo, avançado e modular?

**Ideia:** O **ingênuo** busca e gera; o **avançado** melhora a busca; o **modular** combina componentes trocáveis.

**Como funciona:**

No avançado usam-se índices vetoriais e reordenação. No modular, cada tipo de dado ou tarefa tem seu módulo (texto, imagem, palavra-chave), escolhido conforme a pergunta.

**Para que serve:**

- escolher a complexidade
- trocar partes sem refazer tudo
- combinar fontes

**Atenção:** Comece simples e meça antes de acrescentar módulos.

Nível: intermediário
Fonte: RAG-Driven Generative AI, Denis Rothman, p. 112 do PDF

## Como o feedback humano torna um RAG adaptativo?

**Ideia:** As **avaliações dos usuários** passam a influenciar o que é recuperado e respondido.

**Como funciona:**

Notas baixas disparam ações, como acrescentar ao contexto um documento escrito por especialistas ou corrigir a base.

**Para que serve:**

- suporte ao cliente
- bases que envelhecem
- acompanhar qualidade

**Matemática:**

$$\bar{s} = \frac{1}{n}\sum_{i=1}^{n} s_i$$

S: nota de cada avaliação; um limiar sobre a média aciona a correção.

**Exemplo numérico:**

Notas 1, 2 e 3: média 2; com limiar 4, entra o material do especialista.

**Atenção:** Feedback pode ser enviesado ou malicioso; revise antes de gravar na base.

Nível: intermediário
Fonte: RAG-Driven Generative AI, Denis Rothman, p. 163 do PDF

## Quais tipos de índice o LlamaIndex oferece e quando usar?

**Ideia:** **Vetorial**, em **árvore**, em **lista** e por **palavras-chave**.

**Como funciona:**

O vetorial busca por similaridade; a árvore resume grupos em níveis e desce até o trecho; a lista percorre os nós em sequência; a tabela de palavras-chave casa termos.

**Para que serve:**

- perguntas semânticas (vetorial)
- coleções grandes e resumos (árvore)
- termos exatos (palavras-chave)

**Atenção:** A lista custa mais conforme cresce, pois examina muitos nós.

**Exemplo em código:**

```python
idx = VectorStoreIndex.from_documents(docs)
resp = idx.as_query_engine().query("O que é RAG?")
```

Nível: intermediário
Fonte: RAG-Driven Generative AI, Denis Rothman, p. 97 do PDF

## O que é RAG baseado em grafo de conhecimento?

**Ideia:** Representa os dados como **entidades ligadas por relações** e consulta o grafo.

**Como funciona:**

Um modelo extrai triplas (sujeito, relação, objeto) dos textos. A consulta segue as ligações, reunindo fatos espalhados por vários documentos.

**Para que serve:**

- perguntas que cruzam relações
- visualizar o domínio
- explicar a origem da resposta

**Exemplo:**

Triplas (Ana, trabalha em, Acme) e (Acme, fica em, Recife) respondem em que cidade Ana trabalha.

**Atenção:** Erros de extração viram fatos errados no grafo.

Nível: avançado
Fonte: RAG-Driven Generative AI, Denis Rothman, p. 230 do PDF

## O que é RAG multimodal?

**Ideia:** Recupera e usa **mais de um tipo de dado**, como texto e imagens.

**Como funciona:**

Cada modalidade pode ter seu próprio índice e módulo; o resultado combina a descrição textual com a imagem encontrada.

**Para que serve:**

- manuais com figuras
- inspeção com drones
- catálogos

**Atenção:** Avaliar é mais difícil: texto e imagem precisam ser julgados.

Nível: intermediário
Fonte: RAG-Driven Generative AI, Denis Rothman, p. 137 do PDF
