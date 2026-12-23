# API REST > ASP.NET Core

## Qual a diferença entre Minimal APIs e Controllers?

**Ideia:** **Minimal APIs** declaram o endpoint direto no Program.cs; **Controllers** agrupam ações em classes.

**Como funciona:**

As duas recebem dependências por injeção. Controllers trazem mais estrutura pronta, como convenções de rotas e atributos; as minimais têm menos código e servem bem a serviços pequenos.

**Para que serve:**

- microsserviços e protótipos (minimal)
- APIs grandes com muitas rotas (controllers)
- padronizar o projeto

**Atenção:** Sem organização, o Program.cs de uma API minimal cresce demais; separe em grupos de rotas.

**Exemplo em código:**

```csharp
app.MapGet("/carros/{id}", async (int id, Db db) =>
    await db.Carros.FindAsync(id) is { } c
        ? Results.Ok(c) : Results.NotFound());
```

Nível: básico
Fonte: Programming APIs with C# and .NET, Jesse Liberty e Joseph Dluzen, p. 49 do PDF

## Que problemas do REST o GraphQL tenta resolver?

**Ideia:** **Overfetching** (receber campos demais) e **underfetching** (precisar de várias chamadas).

**Como funciona:**

No GraphQL o cliente declara os campos que quer em uma única consulta, contra um esquema tipado, normalmente em um só endpoint.

**Para que serve:**

- telas com necessidades diferentes
- aplicativos móveis
- agregar várias fontes

**Atenção:** Cache HTTP fica mais difícil e consultas caras precisam de limites.

**Exemplo em código:**

```graphql
query { carro(id: 7) { modelo preco opcoes { nome } } }
```

Nível: intermediário
Fonte: Programming APIs with C# and .NET, Jesse Liberty e Joseph Dluzen, p. 35 do PDF

## Por que usar DTOs em vez de expor a entidade do banco?

**Ideia:** O **DTO** é o formato do contrato da API, separado do modelo de persistência.

**Como funciona:**

Permite esconder colunas internas, combinar dados e mudar o banco sem quebrar os clientes. A conversão pode ser manual ou com bibliotecas de mapeamento.

**Para que serve:**

- não vazar dados sensíveis
- evitar atribuição em massa
- versionar o contrato

**Atenção:** Há custo de manter o mapeamento; um campo novo pode ser esquecido.

**Exemplo em código:**

```csharp
public record CarroDto(int Id, string Modelo, decimal Preco);
```

Nível: básico
Fonte: Programming APIs with C# and .NET, Jesse Liberty e Joseph Dluzen, p. 110 do PDF

## Como validar entradas com FluentValidation?

**Ideia:** As regras ficam em uma classe **validadora**, separada do modelo, escrita em sintaxe fluente.

**Como funciona:**

Cada propriedade recebe uma cadeia de regras. CascadeMode.Stop interrompe a cadeia na primeira falha. Pode-se consultar o resultado ou usar ValidateAndThrow.

**Para que serve:**

- regras complexas
- mensagens consistentes
- testar validação isoladamente

**Atenção:** Devolva 400 com os detalhes; não deixe a exceção virar 500.

**Exemplo em código:**

```csharp
public class CarroValidator : AbstractValidator<CarroDto>
{
    public CarroValidator() =>
        RuleFor(c => c.Modelo).NotEmpty().MaximumLength(50);
}
```

Nível: intermediário
Fonte: Programming APIs with C# and .NET, Jesse Liberty e Joseph Dluzen, p. 67 do PDF

## Como documentar uma API ASP.NET com Swagger?

**Ideia:** O Swagger gera documentação interativa que segue a especificação **OpenAPI**.

**Como funciona:**

Comentários XML descrevem endpoints e parâmetros, e atributos informam os status possíveis. A interface permite testar as chamadas.

**Para que serve:**

- orientar clientes
- testar endpoints
- gerar clientes

**Atenção:** Proteja ou desligue a interface em produção se a API não for pública.

**Exemplo em código:**

```csharp
/// <summary>Busca um carro.</summary>
/// <param name="id">Identificador</param>
[ProducesResponseType(StatusCodes.Status404NotFound)]
[HttpGet("{id}")]
public IActionResult Obter(int id) => Ok();
```

Nível: básico
Fonte: Programming APIs with C# and .NET, Jesse Liberty e Joseph Dluzen, p. 50 do PDF

## Para que serve o .NET Aspire?

**Ideia:** É uma pilha com convenções para criar aplicações **distribuídas e observáveis** em .NET.

**Como funciona:**

Um projeto orquestrador declara serviços, bancos e dependências, sobe tudo junto no desenvolvimento e mostra logs, rastros e métricas em um painel.

**Para que serve:**

- rodar vários serviços localmente
- telemetria com OpenTelemetry
- configurar conexões sem repetição

**Atenção:** Segue opiniões fortes; fugir das convenções dá mais trabalho.

**Exemplo em código:**

```csharp
var db = builder.AddSqlServer("sql").AddDatabase("carros");
builder.AddProject<Projects.Api>("api").WithReference(db);
```

Nível: intermediário
Fonte: Programming APIs with C# and .NET, Jesse Liberty e Joseph Dluzen, p. 121 do PDF
