# API REST > HTTP: métodos e status

## Para que serve cada método HTTP principal?

**Ideia:** GET lê, POST cria ou processa, PUT substitui, PATCH altera parcialmente e DELETE remove.

**Para que serve:**

- desenhar rotas previsíveis
- aproveitar caches
- documentar a API

**Atenção:** GET não deve alterar o estado do servidor.

**Exemplo:**

```http
GET /pedidos/42
POST /pedidos
DELETE /pedidos/42
```

Nível: básico
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Methods

## Qual a diferença entre PUT e PATCH?

**Ideia:** PUT envia a representação completa e substitui o recurso. PATCH envia só a mudança.

**Para que serve:**

- PUT em atualizações completas
- PATCH em alterações pontuais
- economizar dados

**Atenção:** PUT é idempotente; PATCH não é garantidamente.

**Exemplo:**

```http
PATCH /usuarios/7
Content-Type: application/merge-patch+json

{"nome": "Ana"}
```

Nível: básico
Fonte: https://www.rfc-editor.org/rfc/rfc5789

## O que significam as famílias de status HTTP?

**Ideia:** 1xx informa, 2xx indica sucesso, 3xx redireciona, 4xx é erro do cliente e 5xx é erro do servidor.

**Para que serve:**

- tratar respostas
- monitorar a API
- decidir se vale repetir

**Atenção:** Não devolva 200 com um erro escondido no corpo.

Nível: básico
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status

## Quando usar 200, 201 e 204?

**Ideia:** 200 devolve conteúdo, 201 indica que algo foi criado e 204 é sucesso sem corpo.

**Para que serve:**

- 201 após POST que cria
- 204 após DELETE
- 200 em consultas

**Atenção:** Com 201, informe o novo recurso no cabeçalho Location.

**Exemplo:**

```http
HTTP/1.1 201 Created
Location: /pedidos/43
```

Nível: básico
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/201

## Qual a diferença entre 401 e 403?

**Ideia:** 401 significa sem autenticação válida. 403 significa que a identidade é conhecida, mas não tem permissão.

**Para que serve:**

- orientar o cliente a fazer login
- controlar acesso
- depurar tokens

**Atenção:** Às vezes se responde 404 para não revelar que o recurso existe.

Nível: básico
Fonte: https://www.rfc-editor.org/rfc/rfc9110#name-401-unauthorized

## Quando usar 400, 404, 409 e 422?

**Ideia:** 400 é requisição malformada, 404 recurso inexistente, 409 conflito com o estado atual e 422 conteúdo bem formado mas inválido.

**Para que serve:**

- mensagens de erro claras
- validação
- conflitos de versão

**Atenção:** O importante é ser consistente entre 400 e 422 na API toda.

Nível: intermediário
Fonte: https://www.rfc-editor.org/rfc/rfc9110#name-client-error-4xx

## Para que servem os cabeçalhos Content-Type e Accept?

**Ideia:** Content-Type diz o formato do corpo enviado. Accept diz os formatos que o cliente quer receber.

**Para que serve:**

- negociar JSON ou XML
- validar entradas
- upload de arquivos

**Atenção:** Um tipo de corpo não suportado pede status 415.

**Exemplo:**

```http
POST /pedidos
Content-Type: application/json
Accept: application/json
```

Nível: básico
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/Content_negotiation
