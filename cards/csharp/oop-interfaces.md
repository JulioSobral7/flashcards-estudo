# C# > OOP e interfaces

## Qual a diferença entre interface e classe abstrata?

**Ideia:** A interface define um contrato, e uma classe pode implementar várias. A classe abstrata pode ter estado e construtores, mas só se herda de uma.

**Para que serve:**

- interface para capacidades
- classe abstrata para código base comum
- facilitar testes com substitutos

**Atenção:** Desde o C# 8, interfaces podem ter implementação padrão, mas não campos de instância.

**Exemplo:**

```csharp
public interface ILogger { void Log(string msg); }
public abstract class Forma
{
    public abstract double Area();
}
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/fundamentals/types/interfaces

## Qual a diferença entre virtual, override e new?

**Ideia:** virtual permite sobrescrever e override substitui o comportamento. new apenas esconde o membro da base.

**Para que serve:**

- polimorfismo com override
- entender avisos de ocultação
- projetar pontos de extensão

**Atenção:** Com new, o método chamado depende do tipo da variável, não do objeto.

**Exemplo:**

```csharp
class A { public virtual string Nome() => "A"; }
class B : A { public override string Nome() => "B"; }
A x = new B();   // x.Nome() retorna "B"
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/knowing-when-to-use-override-and-new-keywords

## O que são propriedades e por que usar em vez de campos públicos?

**Ideia:** Propriedades expõem dados por get e set, permitindo validar ou calcular sem mudar o contrato público.

**Para que serve:**

- encapsular o estado
- validar entradas
- data binding e serialização

**Atenção:** init permite atribuir só na criação do objeto.

**Exemplo:**

```csharp
public class Conta
{
    public decimal Saldo { get; private set; }
    public required string Titular { get; init; }
}
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/properties

## O que significam os modificadores de acesso?

**Ideia:** public é visível a todos, private só na própria classe e protected também nas derivadas. internal limita ao mesmo assembly.

**Para que serve:**

- esconder detalhes
- definir a superfície de uma biblioteca
- liberar acesso a testes com InternalsVisibleTo

**Atenção:** Membros de classe são private por padrão; classes de nível superior, internal.

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/programming-guide/classes-and-structs/access-modifiers

## O que é injeção de dependência?

**Ideia:** A classe recebe suas dependências de fora, normalmente pelo construtor, em vez de criá-las. Ela depende de abstrações.

**Para que serve:**

- testar com implementações falsas
- trocar implementações
- gerenciar tempo de vida no ASP.NET Core

**Atenção:** Singleton, Scoped e Transient mudam quantas instâncias existem.

**Exemplo:**

```csharp
public class Servico(ILogger logger)
{
    public void Rodar() => logger.Log("ok");
}
builder.Services.AddScoped<Servico>();
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/core/extensions/dependency-injection

## O que são os genéricos?

**Ideia:** Permitem escrever tipos e métodos parametrizados por tipo, com verificação em compilação. Restrições com where limitam os tipos aceitos.

**Para que serve:**

- coleções tipadas
- reaproveitar algoritmos
- evitar boxing

**Atenção:** Diferente dos templates de C++, o tipo genérico existe em tempo de execução no .NET.

**Exemplo:**

```csharp
T Maior<T>(T a, T b) where T : IComparable<T>
    => a.CompareTo(b) >= 0 ? a : b;
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/fundamentals/types/generics

## O que são sealed e static em classes?

**Ideia:** sealed impede a herança. static cria uma classe sem instâncias, apenas com membros estáticos.

**Para que serve:**

- fechar um tipo que não foi projetado para herança
- agrupar utilitários
- declarar métodos de extensão

**Atenção:** Estado estático mutável é compartilhado por todo o processo e dificulta testes.

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/sealed
