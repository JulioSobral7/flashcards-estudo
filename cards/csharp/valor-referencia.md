# C# > Tipos de valor e referência

## Qual a diferença entre tipo de valor e tipo de referência?

**Ideia:** Uma variável de tipo de valor (struct, enum) contém o próprio dado. Uma de tipo de referência (class) aponta para um objeto, e atribuir copia só a referência.

**Para que serve:**

- prever o efeito de uma atribuição
- escolher entre struct e class
- entender passagem de parâmetros

**Atenção:** Tipo de valor nem sempre fica na stack: um campo de classe vive no heap.

**Exemplo:**

```csharp
var a = new[] { 1, 2 };
var b = a;        // mesma referência
b[0] = 9;         // a[0] também é 9
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/value-types

## Quando usar struct em vez de class?

**Ideia:** struct é indicada para valores pequenos, imutáveis e sem identidade própria. class é a escolha padrão.

**Para que serve:**

- coordenadas e cores
- valores criados em grande quantidade
- reduzir alocações

**Atenção:** Uma struct mutável é copiada com facilidade e gera alterações que "somem".

**Exemplo:**

```csharp
public readonly struct Ponto(int x, int y)
{
    public int X { get; } = x;
    public int Y { get; } = y;
}
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/standard/design-guidelines/choosing-between-class-and-struct

## O que são boxing e unboxing?

**Ideia:** Boxing converte um tipo de valor em object, alocando no heap. Unboxing extrai o valor de volta com uma conversão explícita.

**Para que serve:**

- entender custo escondido
- preferir genéricos
- analisar coleções antigas como ArrayList

**Atenção:** O unboxing exige o tipo exato: um int em object não converte direto para long.

**Exemplo:**

```csharp
int n = 5;
object o = n;     // boxing
int m = (int)o;   // unboxing
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/programming-guide/types/boxing-and-unboxing

## Qual a diferença entre ref, out e in?

**Ideia:** Os três passam o argumento por referência. ref lê e escreve, out precisa ser atribuído pelo método e in é somente leitura.

**Para que serve:**

- ref para alterar a variável do chamador
- out para retornos extras, como TryParse
- in para structs grandes

**Atenção:** Um argumento ref precisa estar inicializado; um out, não.

**Exemplo:**

```csharp
if (int.TryParse("42", out var numero))
    Console.WriteLine(numero);
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/language-reference/keywords/method-parameters

## Por que string é imutável?

**Ideia:** string é um tipo de referência cujo conteúdo não muda. Operações como concatenar criam um novo objeto.

**Para que serve:**

- segurança ao compartilhar entre threads
- uso como chave de dicionário
- usar StringBuilder em muitas concatenações

**Atenção:** Concatenar em um laço longo gera muitas alocações.

**Exemplo:**

```csharp
var sb = new StringBuilder();
for (int i = 0; i < 100; i++) sb.Append(i);
string s = sb.ToString();
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/programming-guide/strings/

## O que é um tipo anulável (nullable)?

**Ideia:** int? é um `Nullable<int>`, um valor que aceita null. Em referências, string? é uma anotação que ajuda o compilador a avisar sobre possíveis nulos.

**Para que serve:**

- campos opcionais de banco de dados
- evitar NullReferenceException
- usar os operadores ?. e ??

**Atenção:** A anotação em tipos de referência gera avisos, não verificação em execução.

**Exemplo:**

```csharp
string? nome = null;
int tamanho = nome?.Length ?? 0;
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/nullable-references

## Para que servem os records?

**Ideia:** record é um tipo voltado a dados, com igualdade por valor e sintaxe curta. record class é de referência; record struct é de valor.

**Para que serve:**

- DTOs
- mensagens imutáveis
- cópias com alterações usando with

**Atenção:** A igualdade compara as referências dos campos que são coleções, não o conteúdo.

**Exemplo:**

```csharp
public record Pessoa(string Nome, int Idade);
var a = new Pessoa("Ana", 30);
var b = a with { Idade = 31 };
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/language-reference/builtin-types/record
