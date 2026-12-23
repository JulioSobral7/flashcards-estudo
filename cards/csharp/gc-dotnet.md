# C# > Garbage collector e .NET

## Como funciona o garbage collector do .NET?

**Ideia:** O GC libera objetos que não são mais alcançáveis a partir das raízes e compacta a memória. É geracional.

**Para que serve:**

- entender pausas
- reduzir alocações
- diagnosticar uso de memória

**Atenção:** Ele não libera recursos como arquivos e conexões na hora certa.

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/standard/garbage-collection/fundamentals

## O que são as gerações 0, 1 e 2?

**Ideia:** Objetos novos entram na geração 0, coletada com frequência. Os que sobrevivem sobem para 1 e depois 2.

**Para que serve:**

- explicar o custo de objetos de vida média
- interpretar métricas de coleta
- evitar retenção desnecessária

**Atenção:** Objetos grandes, a partir de 85.000 bytes, vão para o Large Object Heap.

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/standard/garbage-collection/fundamentals

## Para que servem IDisposable e using?

**Ideia:** IDisposable permite liberar recursos de forma determinística. using chama Dispose ao sair do escopo, mesmo com exceção.

**Para que serve:**

- arquivos
- conexões de banco
- streams

**Atenção:** Dispose não libera a memória gerenciada; isso é papel do GC.

**Exemplo:**

```csharp
using var leitor = new StreamReader("dados.txt");
string? linha = leitor.ReadLine();
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/standard/garbage-collection/using-objects

## O que são CLR, IL e JIT?

**Ideia:** O compilador gera a linguagem intermediária (IL). A CLR executa o programa, e o JIT converte a IL em código de máquina durante a execução.

**Para que serve:**

- entender a portabilidade
- explicar o custo da primeira execução
- considerar compilação AOT

**Atenção:** Com Native AOT, a compilação acontece antes da execução e há restrições de reflexão.

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/standard/clr

## Qual a diferença entre .NET Framework e .NET atual?

**Ideia:** O .NET Framework é a versão antiga, só para Windows. O .NET atual (antes .NET Core) é multiplataforma e recebe as novidades.

**Para que serve:**

- planejar migrações
- escolher o alvo de uma biblioteca
- entender projetos legados

**Atenção:** .NET Standard é uma especificação de APIs para compartilhar bibliotecas, não um runtime.

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/core/introduction

## Como tratar exceções corretamente em C#?

**Ideia:** Capture só o que souber tratar e deixe o resto subir. finally roda em qualquer caso.

**Para que serve:**

- registrar e relançar
- converter erros em respostas
- filtrar com when

**Atenção:** throw; preserva a pilha original; throw ex; a perde.

**Exemplo:**

```csharp
try { Processar(); }
catch (IOException e)
{
    log.LogError(e, "falha de E/S");
    throw;
}
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/standard/exceptions/best-practices-for-exceptions
