# IA > Agentes com LangChain

## O que é LCEL?

**Ideia:** A linguagem de expressão do LangChain, que encadeia componentes com o operador **|**.

**Como funciona:**

A saída de um passo vira a entrada do próximo. A cadeia ganha de graça streaming, execução assíncrona e paralela.

**Para que serve:**

- prompt, modelo e parser
- protótipos
- pipelines legíveis

**Atenção:** Fluxos com ciclos e estado pedem LangGraph.

**Exemplo em código:**

```python
cadeia = prompt | llm | StrOutputParser()
cadeia.invoke({"tema": "RAG"})
```

Nível: básico
Fonte: Generative AI with LangChain, 2ª ed., Auffarth e Kuligin, p. 70 do PDF

## Como o LangGraph modela um fluxo?

**Ideia:** Como um **grafo de estados**: nós são funções e arestas definem a ordem.

**Como funciona:**

Cada nó recebe o estado e devolve atualizações. Arestas condicionais escolhem o próximo passo e permitem ciclos. O grafo é compilado antes de rodar.

**Para que serve:**

- agentes com várias etapas
- laços de revisão
- aprovação humana

**Atenção:** Ciclos precisam de condição de parada ou limite de recursão.

**Exemplo em código:**

```python
g = StateGraph(Estado)
g.add_node("analisar", analisar)
g.add_edge(START, "analisar")
g.add_edge("analisar", END)
app = g.compile()
```

Nível: intermediário
Fonte: Generative AI with LangChain, 2ª ed., Auffarth e Kuligin, p. 97 do PDF

## Como funciona o tool calling?

**Ideia:** O modelo não executa a ferramenta: ele **pede** a chamada, com nome e argumentos estruturados.

**Como funciona:**

A aplicação descreve as ferramentas, o modelo devolve o pedido, o código executa e envia o resultado de volta, e o modelo redige a resposta.

**Para que serve:**

- busca na web
- consultar APIs e bancos
- cálculos

**Atenção:** Valide os argumentos: eles são saída de modelo, portanto não confiáveis.

**Exemplo em código:**

```python
@tool
def somar(a: int, b: int) -> int:
    """Soma dois números."""
    return a + b
llm_com = llm.bind_tools([somar])
```

Nível: intermediário
Fonte: Generative AI with LangChain, 2ª ed., Auffarth e Kuligin, p. 214 do PDF

## O que é o padrão ReAct?

**Ideia:** O agente alterna **raciocínio e ação**, usando cada observação para decidir o próximo passo.

**Como funciona:**

O ciclo é pensar, chamar uma ferramenta, ler o resultado e repetir até ter a resposta.

**Para que serve:**

- perguntas em várias etapas
- pesquisa com ferramentas
- automações

**Atenção:** Sem limite de iterações o agente pode entrar em laço e gastar muito.

**Exemplo em código:**

```python
agente = create_react_agent(model=llm, tools=[busca, calc])
```

Nível: intermediário
Fonte: Generative AI with LangChain, 2ª ed., Auffarth e Kuligin, p. 218 do PDF

## O que é o padrão supervisor em sistemas multiagente?

**Ideia:** Um agente **coordena** outros especializados e decide quem atua em cada etapa.

**Como funciona:**

Cada especialista tem poucas ferramentas e um prompt focado. O supervisor recebe os resultados e encaminha ou encerra.

**Para que serve:**

- tarefas com áreas distintas
- reduzir ferramentas por agente
- controlar o fluxo

**Atenção:** Mais agentes significam mais custo e latência; comece com um só.

Nível: avançado
Fonte: Generative AI with LangChain, 2ª ed., Auffarth e Kuligin, p. 255 do PDF

## Para que servem os checkpoints no LangGraph?

**Ideia:** Salvam o **estado do grafo** a cada passo, identificado por uma thread.

**Como funciona:**

Permitem retomar uma conversa, voltar a um ponto anterior e pausar para aprovação humana.

**Para que serve:**

- memória de conversa
- recuperação de falhas
- depuração voltando no tempo

**Atenção:** O checkpointer em memória se perde ao reiniciar; em produção use um banco.

**Exemplo em código:**

```python
app = g.compile(checkpointer=MemorySaver())
cfg = {"configurable": {"thread_id": "t1"}}
app.invoke(entrada, config=cfg)
```

Nível: avançado
Fonte: Generative AI with LangChain, 2ª ed., Auffarth e Kuligin, p. 130 do PDF
