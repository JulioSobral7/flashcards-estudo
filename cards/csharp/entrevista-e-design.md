# C# > Entrevista e design

## Como estruturar uma resposta com o método STAR?

**Ideia:** STAR organiza respostas a perguntas comportamentais em **Situação, Tarefa, Ação e Resultado**.

**Como funciona:**

Descreva o contexto em poucas frases, diga qual era a sua responsabilidade, detalhe o que você fez (é a maior parte) e termine com o resultado, de preferência com números.

**Para que serve:**

- perguntas sobre conflitos e prazos
- contar projetos
- preparar exemplos antes da entrevista

**Exemplo:**

“A API demorava 3 s (S); eu devia reduzir isso (T); criei índices e cache (A); caiu para 300 ms (R).”

**Atenção:** Use “eu” nas ações, para ficar clara a sua contribuição.

Nível: básico
Fonte: C# Interview Guide, Koffi (Packt), p. 64 do PDF

## O que são os princípios SOLID?

**Ideia:** Cinco princípios para código orientado a objetos fácil de **mudar**.

**Como funciona:**

Responsabilidade única; aberto para extensão e fechado para modificação; substituição de Liskov (a derivada serve onde a base é esperada); segregação de interfaces (interfaces pequenas); inversão de dependência (depender de abstrações).

**Para que serve:**

- revisar código
- reduzir acoplamento
- facilitar testes

**Atenção:** São diretrizes. Aplicá-las sem necessidade cria camadas demais.

**Exemplo em código:**

```csharp
public class Pedido(IRepositorio repo)  // abstração
{
    public void Fechar() => repo.Salvar(this);
}
```

Nível: intermediário
Fonte: C# Interview Guide, Koffi (Packt), p. 138 do PDF

## Como implementar um Singleton seguro entre threads?

**Ideia:** Garante **uma única instância** com construtor privado e um ponto de acesso global.

**Como funciona:**

Lazy<T> cria a instância no primeiro uso e, por padrão, é seguro entre threads, dispensando lock manual.

**Para que serve:**

- cache em memória
- configuração
- recurso caro e compartilhado

**Atenção:** Singleton dificulta testes; em ASP.NET prefira registrar o serviço como Singleton na injeção de dependência.

**Exemplo em código:**

```csharp
public sealed class Config
{
    private static readonly Lazy<Config> _i = new(() => new Config());
    public static Config Instancia => _i.Value;
    private Config() { }
}
```

Nível: intermediário
Fonte: C# Interview Guide, Koffi (Packt), p. 147 do PDF

## O que é um método de extensão?

**Ideia:** Um método estático que pode ser chamado como se fosse **do próprio tipo**, sem alterá-lo.

**Como funciona:**

É declarado em uma classe estática, e o primeiro parâmetro recebe this. É a base dos operadores do LINQ.

**Para que serve:**

- acrescentar utilidades a tipos de terceiros
- LINQ
- APIs fluentes

**Atenção:** Um método de instância com a mesma assinatura tem prioridade sobre a extensão.

**Exemplo em código:**

```csharp
public static class Textos
{
    public static int Palavras(this string s) =>
        s.Split(' ', StringSplitOptions.RemoveEmptyEntries).Length;
}
```

Nível: básico
Fonte: C# Interview Guide, Koffi (Packt), p. 115 do PDF

## O que são atributos e reflection?

**Ideia:** **Atributos** anexam metadados ao código; **reflection** lê tipos e metadados em tempo de execução.

**Como funciona:**

Com reflection é possível descobrir propriedades, métodos e atributos e até invocá-los. Serializadores, frameworks de teste e validação usam isso.

**Para que serve:**

- serialização
- descoberta de testes
- mapeamento de objetos

**Atenção:** É mais lento e foge da verificação de tipos; guarde o resultado em cache ou use source generators.

**Exemplo em código:**

```csharp
foreach (var p in typeof(Pessoa).GetProperties())
    Console.WriteLine($"{p.Name}: {p.PropertyType.Name}");
```

Nível: intermediário
Fonte: C# Interview Guide, Koffi (Packt), p. 223 do PDF

## Como escrever um bom teste unitário?

**Ideia:** Testa **um comportamento** de uma unidade, isolada de banco, rede e relógio.

**Como funciona:**

O padrão Arrange, Act, Assert separa preparação, execução e verificação. Dependências são trocadas por dublês por meio de interfaces.

**Para que serve:**

- evitar regressões
- refatorar com segurança
- documentar o comportamento

**Atenção:** Cobertura alta não prova que as asserções são boas.

**Exemplo em código:**

```csharp
[Fact]
public void Somar_DoisNumeros_RetornaTotal()
{
    var calc = new Calculadora();
    Assert.Equal(5, calc.Somar(2, 3));
}
```

Nível: básico
Fonte: C# Interview Guide, Koffi (Packt), p. 166 do PDF
