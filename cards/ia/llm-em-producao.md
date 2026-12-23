# IA > LLM em produção

## O que é LoRA?

**Ideia:** Ajusta um modelo grande treinando apenas **matrizes pequenas** somadas aos pesos congelados.

**Como funciona:**

A atualização de cada matriz é o produto de duas de posto baixo. Treina-se uma fração dos parâmetros, com muito menos memória. A QLoRA ainda guarda o modelo base em 4 bits.

**Para que serve:**

- fine-tuning em uma única GPU
- um adaptador por tarefa
- experimentar rápido

**Matemática:**

$$W' = W + \frac{\alpha}{r} BA$$

W: pesos congelados; B (d×r) e A (r×d): treináveis; r: posto; α: escala.

**Exemplo numérico:**

Uma camada 4096x4096 tem 16.777.216 pesos; com r = 8, a LoRA treina 65.536.

**Gráfico:**

![Parâmetros treináveis conforme o posto r.](../img/lora.png)

*Parâmetros treináveis conforme o posto r.*

**Atenção:** Posto baixo demais limita o quanto o comportamento muda.

Nível: avançado
Fonte: LLM Engineer's Handbook, Iusztin e Labonne, p. 246 do PDF

## Como o DPO alinha um modelo a preferências?

**Ideia:** Treina direto com pares **resposta preferida e rejeitada**, sem modelo de recompensa separado.

**Como funciona:**

A perda aumenta a probabilidade relativa da preferida em comparação com um modelo de referência, que evita que o modelo se afaste demais. É mais simples e estável que o RLHF clássico.

**Para que serve:**

- ajustar tom e estilo
- reduzir respostas indesejadas
- alinhar após o fine-tuning supervisionado

**Matemática:**

$$L = -\ln \sigma\left(\beta \left[\ln\frac{\pi(y_w|x)}{\pi_{ref}(y_w|x)} - \ln\frac{\pi(y_l|x)}{\pi_{ref}(y_l|x)}\right]\right)$$

Π: modelo; πref: referência; yw: preferida; yl: rejeitada; β: rigidez.

**Exemplo numérico:**

No início o modelo é igual à referência, a diferença é 0 e a perda é ln 2 ≈ 0,69.

**Atenção:** A qualidade depende dos pares; preferências inconsistentes viram ruído.

Nível: avançado
Fonte: LLM Engineer's Handbook, Iusztin e Labonne, p. 279 do PDF

## O que é quantização de um LLM?

**Ideia:** Guarda os pesos com **menos bits**, reduzindo memória e acelerando a inferência.

**Como funciona:**

Os valores são mapeados para inteiros com um fator de escala. Há quantização após o treino (GPTQ, AWQ, formatos GGUF) e treino ciente de quantização.

**Para que serve:**

- rodar modelos localmente
- baratear o serviço
- dispositivos móveis

**Matemática:**

$$q = \text{round}\left(\frac{x}{s}\right) + z, \qquad \hat{x} = s\,(q - z)$$

S: escala; z: ponto zero; q: inteiro.

**Exemplo numérico:**

7 bilhões de parâmetros: cerca de 14 GB em 16 bits e 3,5 GB em 4 bits.

**Gráfico:**

![Valores originais e quantizados com 3 bits.](../img/quantizacao.png)

*Valores originais e quantizados com 3 bits.*

**Atenção:** Poucos bits degradam a qualidade; avalie na sua tarefa.

Nível: intermediário
Fonte: LLM Engineer's Handbook, Iusztin e Labonne, p. 344 do PDF

## Para que serve o KV cache?

**Ideia:** Guarda as **chaves e valores** dos tokens já processados para não recalculá-los.

**Como funciona:**

Ao gerar um token novo, só ele passa pelas projeções; a atenção consulta o cache. O preço é memória, que cresce com o contexto, o lote e o número de camadas.

**Para que serve:**

- geração rápida
- conversas longas
- dimensionar GPU

**Matemática:**

$$\text{bytes} = 2 \cdot L \cdot n \cdot d_{kv} \cdot b$$

L: camadas; n: tokens; dkv: dimensão das chaves por camada; b: bytes por valor.

**Exemplo numérico:**

32 camadas, 4096 tokens, dimensão 4096 e 2 bytes: cerca de 2 GB por sequência.

**Atenção:** Contexto longo pode esgotar a memória antes dos pesos.

Nível: intermediário
Fonte: LLM Engineer's Handbook, Iusztin e Labonne, p. 323 do PDF

## Como funciona o speculative decoding?

**Ideia:** Um modelo **pequeno propõe** vários tokens e o **grande verifica** todos de uma vez.

**Como funciona:**

Os tokens aceitos são aproveitados; no primeiro rejeitado, o modelo grande corrige e o processo recomeça. A regra de aceitação preserva a distribuição do modelo grande.

**Para que serve:**

- reduzir latência
- aproveitar a paralelização da GPU
- texto previsível como código

**Matemática:**

$$P(\text{aceitar}) = \min\left(1, \frac{p(x)}{q(x)}\right)$$

P: modelo grande; q: modelo de rascunho; x: token proposto.

**Exemplo numérico:**

Se q dá 0,6 e p dá 0,3 ao token, ele é aceito com probabilidade 0,5.

**Atenção:** Com rascunho ruim há muitas rejeições e pouco ganho.

Nível: avançado
Fonte: LLM Engineer's Handbook, Iusztin e Labonne, p. 326 do PDF

## O que é a arquitetura FTI de um sistema de ML?

**Ideia:** Separa o sistema em três pipelines: **features, treino e inferência**.

**Como funciona:**

A de features transforma dados e grava na feature store; a de treino lê features e grava o modelo no registry; a de inferência usa os dois para responder. Cada uma escala e é implantada de forma independente.

**Para que serve:**

- evitar código monolítico
- evitar diferença entre treino e produção
- dividir trabalho entre equipes

**Atenção:** A interface entre elas (store e registry) precisa ser versionada.

Nível: intermediário
Fonte: LLM Engineer's Handbook, Iusztin e Labonne, p. 46 do PDF
