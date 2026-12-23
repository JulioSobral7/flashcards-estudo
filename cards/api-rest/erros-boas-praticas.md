# API REST > Erros e boas práticas

## Como deve ser uma resposta de erro?

**Ideia:** Status correto e corpo consistente, com tipo, título e detalhe. O padrão Problem Details define esse formato.

**Para que serve:**

- clientes tratarem erros
- suporte
- documentação

**Atenção:** Não exponha pilha de chamadas nem detalhes internos.

**Exemplo:**

```json
{
  "type": "https://exemplo.com/erros/saldo",
  "title": "Saldo insuficiente",
  "status": 409
}
```

Nível: intermediário
Fonte: https://www.rfc-editor.org/rfc/rfc9457

## Por que validar a entrada no servidor?

**Ideia:** Qualquer pessoa pode chamar a API sem passar pela interface. O servidor não pode confiar no cliente.

**Para que serve:**

- evitar dados inválidos
- prevenir injeção
- devolver erros claros

**Atenção:** Aceite só os campos esperados para evitar atribuição em massa.

Nível: básico
Fonte: https://cheatsheetseries.owasp.org/cheatsheets/Input_Validation_Cheat_Sheet.html

## Como evitar injeção de SQL?

**Ideia:** Use consultas parametrizadas, que separam o comando dos dados. Não concatene entrada do usuário.

**Para que serve:**

- toda consulta ao banco
- revisão de código
- uso correto de ORMs

**Atenção:** Um ORM também fica vulnerável se você montar SQL com texto.

**Exemplo:**

```python
cur.execute("SELECT * FROM usuarios WHERE id = ?", (uid,))
```

Nível: básico
Fonte: https://cheatsheetseries.owasp.org/cheatsheets/SQL_Injection_Prevention_Cheat_Sheet.html

## Para que serve o OpenAPI?

**Ideia:** É uma especificação para descrever APIs HTTP em YAML ou JSON, legível por pessoas e ferramentas.

**Para que serve:**

- gerar documentação interativa
- gerar clientes
- validar o contrato

**Atenção:** A descrição só ajuda se for mantida junto com o código.

**Exemplo:**

```yaml
paths:
  /pedidos:
    get:
      responses:
        "200": {description: OK}
```

Nível: básico
Fonte: https://spec.openapis.org/oas/latest.html

## Como lidar com operações demoradas?

**Ideia:** Responda 202 Accepted, processe em segundo plano e ofereça um recurso para consultar o andamento.

**Para que serve:**

- relatórios
- processamento de vídeo
- importações grandes

**Atenção:** 202 não garante que a operação vai dar certo.

**Exemplo:**

```http
HTTP/1.1 202 Accepted
Location: /tarefas/99
```

Nível: intermediário
Fonte: https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Status/202

## O que são retentativas com backoff exponencial?

**Ideia:** Ao falhar, o cliente espera intervalos cada vez maiores, com variação aleatória, antes de tentar de novo.

**Para que serve:**

- erros 429 e 503
- falhas temporárias de rede
- evitar avalanche de chamadas

**Atenção:** Só repita operações idempotentes e limite o número de tentativas.

**Exemplo:**

```python
for tentativa in range(5):
    if chamar():
        break
    time.sleep(2 ** tentativa + random.random())
```

Nível: intermediário
Fonte: https://learn.microsoft.com/azure/architecture/patterns/retry
