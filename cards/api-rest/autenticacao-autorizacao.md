# API REST > Autenticação e autorização

## Qual a diferença entre autenticação e autorização?

**Ideia:** Autenticação confirma quem é o usuário. Autorização decide o que ele pode fazer.

**Para que serve:**

- desenhar o controle de acesso
- escolher entre 401 e 403
- auditar permissões

**Atenção:** Estar logado não significa poder acessar o recurso de outra pessoa.

Nível: básico
Fonte: https://cheatsheetseries.owasp.org/cheatsheets/Authorization_Cheat_Sheet.html

## O que é um JWT?

**Ideia:** É um token com três partes (cabeçalho, dados e assinatura). O servidor verifica a assinatura sem consultar uma sessão.

**Para que serve:**

- APIs sem sessão
- comunicação entre serviços
- carregar identidade e expiração

**Atenção:** O conteúdo é apenas codificado, não cifrado; não guarde segredos nele.

**Exemplo:**

```http
GET /perfil
Authorization: Bearer <token>
```

Nível: intermediário
Fonte: https://www.rfc-editor.org/rfc/rfc7519

## Para que serve o OAuth 2.0?

**Ideia:** Permite que um aplicativo acesse recursos em nome do usuário sem receber a senha dele.

**Para que serve:**

- login com provedores
- integrações entre serviços
- permissões limitadas por escopo

**Atenção:** OAuth trata de autorização; para identidade usa-se OpenID Connect.

Nível: intermediário
Fonte: https://www.rfc-editor.org/rfc/rfc6749

## Quando usar uma API key?

**Ideia:** É um segredo que identifica um aplicativo ou projeto, simples de emitir e revogar.

**Para que serve:**

- integrações entre servidores
- limites de uso
- identificar o consumidor

**Atenção:** Nunca coloque a chave em código no repositório ou no navegador.

Nível: básico
Fonte: https://cheatsheetseries.owasp.org/cheatsheets/REST_Security_Cheat_Sheet.html

## Como armazenar senhas?

**Ideia:** Guarde apenas um hash lento, com salt, feito por algoritmo próprio para senhas como Argon2 ou bcrypt.

**Para que serve:**

- cadastro e login
- reduzir o dano de um vazamento
- ajustar o custo com o tempo

**Atenção:** SHA-256 puro é rápido demais para senhas.

Nível: intermediário
Fonte: https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html

## O que é CORS?

**Ideia:** É o mecanismo pelo qual o servidor autoriza o navegador a permitir chamadas vindas de outra origem.

**Para que serve:**

- front-end e API em domínios diferentes
- restringir origens
- entender requisições OPTIONS

**Atenção:** CORS protege no navegador; não substitui autenticação.

**Exemplo:**

```http
Access-Control-Allow-Origin: https://app.exemplo.com
```

Nível: intermediário
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Guides/CORS
