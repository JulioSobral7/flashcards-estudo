# API REST > Versionamento e paginação

## Por que e como versionar uma API?

**Ideia:** Para mudar o contrato sem quebrar clientes. A versão pode ir na URL, em um cabeçalho ou no tipo de mídia.

**Para que serve:**

- mudanças incompatíveis
- migração gradual
- avisar descontinuação

**Atenção:** Acrescentar um campo opcional normalmente não exige nova versão.

**Exemplo:**

```http
GET /v2/pedidos
```

Nível: intermediário
Fonte: https://learn.microsoft.com/azure/architecture/best-practices/api-design

## Qual a diferença entre paginação por offset e por cursor?

**Ideia:** Offset pula N registros; cursor continua a partir do último item visto.

**Para que serve:**

- offset em telas com número de página
- cursor em listas grandes ou que mudam
- rolagem infinita

**Atenção:** Com offset, inserções podem repetir ou pular itens.

**Exemplo:**

```http
GET /itens?limit=20&offset=40
GET /itens?limit=20&cursor=abc123
```

Nível: intermediário
Fonte: https://docs.github.com/rest/using-the-rest-api/using-pagination-in-the-rest-api

## Por que limitar o tamanho da página?

**Ideia:** Sem limite, uma chamada pode trazer a tabela inteira e derrubar desempenho e memória.

**Para que serve:**

- definir padrão e máximo
- proteger o servidor
- respostas rápidas

**Atenção:** Informe no resultado se há próxima página.

Nível: básico
Fonte: https://learn.microsoft.com/azure/architecture/best-practices/api-design

## O que é rate limiting?

**Ideia:** Limita quantas requisições um cliente pode fazer em um período. O excesso recebe 429.

**Para que serve:**

- proteger contra abuso
- dividir capacidade
- controlar custos

**Atenção:** Envie Retry-After para o cliente saber quando tentar de novo.

**Exemplo:**

```http
HTTP/1.1 429 Too Many Requests
Retry-After: 30
```

Nível: intermediário
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/429

## Como funciona o cache com ETag?

**Ideia:** O servidor envia um identificador da versão. O cliente o devolve e, se nada mudou, recebe 304 sem corpo.

**Para que serve:**

- economizar banda
- evitar sobrescrita com If-Match
- recursos pouco alterados

**Atenção:** Defina também Cache-Control para dizer por quanto tempo usar o cache.

**Exemplo:**

```http
GET /perfil
If-None-Match: "v3"
```

Nível: avançado
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/ETag
