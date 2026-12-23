# API REST > Recursos, rotas e idempotência

## O que define uma API REST?

**Ideia:** É um estilo de arquitetura sobre recursos identificados por URIs, com interface uniforme e requisições sem estado.

**Para que serve:**

- integrar sistemas
- escalar servidores
- usar caches e ferramentas HTTP

**Atenção:** Usar JSON sobre HTTP não torna uma API REST por si só.

Nível: intermediário
Fonte: https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm

## Como nomear rotas?

**Ideia:** Use substantivos no plural para recursos; o método HTTP já expressa a ação.

**Para que serve:**

- rotas previsíveis
- hierarquia clara
- documentação simples

**Atenção:** Evite aninhar além de dois níveis.

**Exemplo:**

```http
GET /clientes/5/pedidos      # bom
GET /buscarPedidosDoCliente  # evite
```

Nível: básico
Fonte: https://learn.microsoft.com/azure/architecture/best-practices/api-design

## O que significa ser stateless (sem estado)?

**Ideia:** Cada requisição traz tudo que o servidor precisa para atendê-la; ele não depende de contexto de chamadas anteriores.

**Para que serve:**

- balancear carga
- reiniciar servidores sem perda
- escalar horizontalmente

**Atenção:** Dados podem continuar no banco; o que não se guarda é a sessão da conversa.

Nível: intermediário
Fonte: https://ics.uci.edu/~fielding/pubs/dissertation/rest_arch_style.htm

## O que é idempotência?

**Ideia:** Repetir a mesma requisição produz o mesmo efeito no servidor que fazê-la uma vez.

**Para que serve:**

- repetir chamadas após falha de rede
- pagamentos
- filas com reentrega

**Atenção:** GET, PUT e DELETE são idempotentes; POST não. A resposta pode mudar entre repetições.

Nível: intermediário
Fonte: https://developer.mozilla.org/en-US/docs/Glossary/Idempotent

## Como tornar um POST seguro para repetir?

**Ideia:** O cliente envia uma chave única; o servidor guarda o resultado e, se a chave voltar, devolve o mesmo resultado sem executar de novo.

**Para que serve:**

- cobranças
- criação de pedidos
- clientes em redes instáveis

**Atenção:** A gravação da chave e a operação precisam ser atômicas.

**Exemplo:**

```http
POST /pagamentos
Idempotency-Key: 6f1c2a9e
```

Nível: avançado
Fonte: https://datatracker.ietf.org/doc/draft-ietf-httpapi-idempotency-key-header/

## Qual a diferença entre parâmetro de rota e de query string?

**Ideia:** A rota identifica o recurso; a query ajusta a consulta, com filtros, ordenação e página.

**Para que serve:**

- filtros opcionais
- ordenação
- paginação

**Atenção:** Não coloque segredos na URL: ela costuma aparecer em logs.

**Exemplo:**

```http
GET /produtos/10
GET /produtos?categoria=livro&ordem=preco
```

Nível: básico
Fonte: https://developer.mozilla.org/en-US/docs/Web/URI
