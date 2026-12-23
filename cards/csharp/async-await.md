# C# > async e await

## O que fazem async e await?

**Ideia:** await suspende o método até a tarefa terminar, liberando a thread para outro trabalho. async habilita o uso de await.

**Para que serve:**

- chamadas de rede e disco
- manter a interface responsiva
- escalar servidores

**Atenção:** async não cria uma thread nova por si só.

**Exemplo:**

```csharp
async Task<string> Baixar(HttpClient http, string url)
{
    return await http.GetStringAsync(url);
}
```

Nível: básico
Fonte: https://learn.microsoft.com/dotnet/csharp/asynchronous-programming/

## Quando usar Task.Run?

**Ideia:** Task.Run coloca um trabalho no thread pool. É indicado para processamento pesado de CPU, não para esperar I/O.

**Para que serve:**

- cálculos longos em apps com interface
- paralelizar tarefas independentes
- tirar trabalho da thread de UI

**Atenção:** Em ASP.NET Core, envolver I/O em Task.Run só gasta uma thread a mais.

**Exemplo:**

```csharp
int total = await Task.Run(() => CalculoPesado());
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/csharp/asynchronous-programming/async-scenarios

## Por que evitar async void?

**Ideia:** Um método async void não pode ser aguardado, e suas exceções não voltam ao chamador.

**Para que serve:**

- retornar Task por padrão
- reservar void para manipuladores de eventos
- facilitar testes

**Atenção:** Uma exceção não tratada em async void pode derrubar o processo.

**Exemplo:**

```csharp
async Task SalvarAsync() { await Task.Delay(10); }
```

Nível: intermediário
Fonte: https://learn.microsoft.com/archive/msdn-magazine/2013/march/async-await-best-practices-in-asynchronous-programming

## Por que .Result e .Wait() podem causar deadlock?

**Ideia:** Eles bloqueiam a thread. Se a continuação precisa voltar para essa mesma thread (contexto de sincronização), as duas esperam para sempre.

**Para que serve:**

- usar await em toda a cadeia
- depurar travamentos em UI
- revisar código legado

**Atenção:** ASP.NET Core não tem esse contexto, mas bloquear ainda esgota o thread pool.

Nível: avançado
Fonte: https://devblogs.microsoft.com/dotnet/configureawait-faq/

## Como executar várias tarefas ao mesmo tempo?

**Ideia:** Inicie as tarefas e aguarde todas com Task.WhenAll. Aguardar uma a uma executa em sequência.

**Para que serve:**

- várias requisições independentes
- reduzir latência
- Task.WhenAny para a primeira que terminar

**Atenção:** Limite a concorrência quando forem muitas chamadas.

**Exemplo:**

```csharp
var a = http.GetStringAsync(url1);
var b = http.GetStringAsync(url2);
string[] r = await Task.WhenAll(a, b);
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/api/system.threading.tasks.task.whenall

## Para que serve o CancellationToken?

**Ideia:** É um sinal de cancelamento cooperativo: quem chama pede para parar, e o método verifica e encerra.

**Para que serve:**

- tempo limite
- requisição abandonada pelo cliente
- botão de cancelar

**Atenção:** Sem repassar o token às chamadas internas, nada é interrompido.

**Exemplo:**

```csharp
using var cts = new CancellationTokenSource(TimeSpan.FromSeconds(5));
await Task.Delay(1000, cts.Token);
```

Nível: intermediário
Fonte: https://learn.microsoft.com/dotnet/standard/threading/cancellation-in-managed-threads

## Para que serve ConfigureAwait(false)?

**Ideia:** Diz ao await que a continuação não precisa voltar ao contexto original.

**Para que serve:**

- código de bibliotecas
- evitar trocas desnecessárias de contexto
- reduzir risco de deadlock

**Atenção:** Não use se o código seguinte precisa mexer na interface gráfica.

**Exemplo:**

```csharp
await stream.WriteAsync(dados).ConfigureAwait(false);
```

Nível: avançado
Fonte: https://devblogs.microsoft.com/dotnet/configureawait-faq/
