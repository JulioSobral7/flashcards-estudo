# C# > Coleções e LINQ

## Quando usar array, `List<T>` ou `Dictionary<TKey,TValue>`?

**Ideia:** Array tem tamanho fixo, `List<T>` cresce conforme necessário e Dictionary busca por chave em O(1) em média.

**Para que serve:**

- array para tamanho conhecido
- List como sequência padrão
- Dictionary para consultas por identificador

**Atenção:** Procurar um item em uma List é O(n).

**Exemplo:**

```csharp
var idades = new Dictionary<string, int> { ["ana"] = 30 };
if (idades.TryGetValue("ana", out var i))
    Console.WriteLine(i);
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/standard/collections/

## O que é LINQ?

**Ideia:** É um conjunto de operações de consulta integradas à linguagem, para filtrar, projetar e agrupar dados de várias fontes.

**Para que serve:**

- filtrar coleções
- consultar bancos com Entity Framework
- transformar dados sem laços manuais

**Atenção:** Sobre IQueryable, a consulta é traduzida (por exemplo, para SQL).

**Exemplo:**

```csharp
var nomes = pessoas
    .Where(p => p.Idade >= 18)
    .OrderBy(p => p.Nome)
    .Select(p => p.Nome);
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/linq/

## O que é execução adiada (deferred execution) no LINQ?

**Ideia:** A consulta não roda quando é declarada, e sim quando é percorrida. Cada nova enumeração roda tudo de novo.

**Para que serve:**

- compor consultas
- evitar trabalho desnecessário
- materializar com ToList quando precisar

**Atenção:** Alterar a fonte antes de enumerar muda o resultado.

**Exemplo:**

```csharp
var lista = new List<int> { 1, 2 };
var pares = lista.Where(n => n % 2 == 0);
lista.Add(4);
Console.WriteLine(pares.Count());  // 2
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/linq/get-started/introduction-to-linq-queries

## Qual a diferença entre `IEnumerable<T>` e `IQueryable<T>`?

**Ideia:** IEnumerable executa os filtros em memória, com delegates. IQueryable guarda expressões que o provedor traduz para a fonte de dados.

**Para que serve:**

- filtrar no banco antes de trazer
- escolher o tipo de retorno
- investigar consultas lentas

**Atenção:** Converter cedo para IEnumerable faz o filtro rodar na aplicação.

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/api/system.linq.iqueryable-1

## Qual a diferença entre First, FirstOrDefault e Single?

**Ideia:** First devolve o primeiro e lança exceção se não houver. FirstOrDefault devolve o padrão do tipo. Single exige exatamente um.

**Para que serve:**

- buscar o primeiro resultado
- tratar ausência
- garantir unicidade

**Atenção:** SingleOrDefault ainda lança exceção se houver mais de um.

**Exemplo:**

```csharp
int[] v = [1, 2, 3];
var a = v.First(x => x > 1);            // 2
var b = v.FirstOrDefault(x => x > 9);   // 0
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/api/system.linq.enumerable.single

## O que faz o GroupBy?

**Ideia:** Agrupa elementos por uma chave. Cada grupo tem a chave e a sequência de itens correspondentes.

**Para que serve:**

- relatórios
- totais por categoria
- organizar dados antes de exibir

**Atenção:** No Entity Framework, nem toda forma de agrupamento é traduzida para SQL.

**Exemplo:**

```csharp
var total = vendas
    .GroupBy(v => v.Cidade)
    .Select(g => new { g.Key, Soma = g.Sum(v => v.Valor) });
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/linq/standard-query-operators/grouping-data

## Para que serve yield return?

**Ideia:** Cria um iterador que produz um item por vez, pausando entre eles. O compilador monta a máquina de estados.

**Para que serve:**

- sequências grandes ou infinitas
- ler arquivos linha a linha
- evitar listas intermediárias

**Atenção:** O corpo só roda quando alguém enumera, inclusive as validações.

**Exemplo:**

```csharp
IEnumerable<int> Pares()
{
    for (int i = 0; ; i += 2) yield return i;
}
var tres = Pares().Take(3);  // 0, 2, 4
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/language-reference/statements/yield

## Quando usar `HashSet<T>`?

**Ideia:** É um conjunto sem repetidos, com busca, inserção e remoção em O(1) em média.

**Para que serve:**

- remover duplicatas
- testar pertinência muitas vezes
- união e interseção

**Atenção:** Depende de Equals e GetHashCode coerentes no tipo guardado.

**Exemplo:**

```csharp
var vistos = new HashSet<int>();
bool novo = vistos.Add(1);    // true
bool denovo = vistos.Add(1);  // false
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/api/system.collections.generic.hashset-1
