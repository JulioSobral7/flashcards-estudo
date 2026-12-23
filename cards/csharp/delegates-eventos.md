# C# > Delegates e eventos

## O que é um delegate?

**Ideia:** É um tipo que representa referências a métodos com uma assinatura definida. Permite passar comportamento como argumento.

**Para que serve:**

- callbacks
- base dos eventos
- estratégias trocáveis

**Atenção:** Um delegate pode apontar para vários métodos (multicast).

**Exemplo:**

```csharp
delegate int Operacao(int a, int b);
Operacao soma = (a, b) => a + b;
Console.WriteLine(soma(2, 3));  // 5
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/programming-guide/delegates/

## Qual a diferença entre Func, Action e Predicate?

**Ideia:** São delegates prontos. Func devolve valor, Action não devolve e `Predicate<T>` recebe um T e devolve bool.

**Para que serve:**

- evitar declarar delegates próprios
- parâmetros de métodos
- expressões lambda

**Atenção:** Em Func, o último parâmetro de tipo é o retorno.

**Exemplo:**

```csharp
Func<int, string> f = n => $"n={n}";
Action<string> imprimir = Console.WriteLine;
imprimir(f(1));
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/api/system.func-2

## O que é um evento e como difere de um delegate?

**Ideia:** event expõe um delegate de forma restrita: fora da classe só é possível assinar (+=) e cancelar (-=). Só a própria classe dispara.

**Para que serve:**

- interfaces gráficas
- notificações (padrão observer)
- desacoplar emissor e ouvintes

**Atenção:** Use ?.Invoke para não falhar quando não houver assinantes.

**Exemplo:**

```csharp
class Botao
{
    public event EventHandler? Clicado;
    public void Clicar() => Clicado?.Invoke(this, EventArgs.Empty);
}
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/programming-guide/events/

## Como eventos podem causar vazamento de memória?

**Ideia:** O emissor guarda referência ao assinante. Se o emissor vive mais, o assinante não é coletado.

**Para que serve:**

- cancelar a assinatura com -=
- implementar IDisposable
- revisar eventos estáticos

**Atenção:** Uma lambda anônima não pode ser removida se a referência não for guardada.

**Exemplo:**

```csharp
EventHandler h = (s, e) => Atualizar();
botao.Clicado += h;
botao.Clicado -= h;
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/standard/events/

## O que é uma closure em C#?

**Ideia:** Uma lambda que usa variáveis externas captura a própria variável, não uma cópia do valor. Ela vive enquanto a lambda viver.

**Para que serve:**

- callbacks com contexto
- filtros parametrizados
- entender bugs em laços

**Atenção:** Em um for, todas as lambdas compartilham a mesma variável de controle.

**Exemplo:**

```csharp
var acoes = new List<Action>();
for (int i = 0; i < 3; i++)
    acoes.Add(() => Console.Write(i));
acoes.ForEach(a => a());  // 333
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/language-reference/operators/lambda-expressions
