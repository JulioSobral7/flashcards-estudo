# C++ > Alto desempenho

## Por que a ordem de acesso à memória muda o desempenho?

**Ideia:** A CPU traz dados para o **cache** em blocos. Acessar vizinhos aproveita o bloco; pular pela memória o desperdiça.

**Como funciona:**

Percorrer uma matriz por linhas segue o layout contíguo do C++. Percorrer por colunas salta uma linha inteira a cada acesso e expulsa dados do cache antes de reutilizá-los (**cache thrashing**).

**Para que serve:**

- laços sobre matrizes e imagens
- escolher vector em vez de list
- separar campos quentes e frios

**Exemplo:**

O trecho com os mesmos elementos e a mesma quantidade de operações pode ficar várias vezes mais lento só pela ordem dos índices.

**Atenção:** Meça com otimizações ligadas; o efeito depende do tamanho dos dados e da máquina.

**Exemplo em código:**

```cpp
for (int i = 0; i < n; ++i)
    for (int j = 0; j < n; ++j)
        m[i][j] = 0;   // por linhas: rápido
// trocar para m[j][i] salta na memória
```

Nível: intermediário
Fonte: C++ High Performance, 2ª ed., Andrist e Sehr, p. 130 do PDF

## O que são views da biblioteca de ranges (C++20)?

**Ideia:** São adaptadores **preguiçosos** que transformam uma sequência sem copiá-la.

**Como funciona:**

As views são compostas com o operador |. Nada é calculado até alguém percorrer o resultado, e cada elemento atravessa a cadeia uma única vez.

**Para que serve:**

- filtrar e transformar sem vetores intermediários
- legibilidade
- sequências grandes

**Atenção:** A view não é dona dos dados: se o contêiner morrer, ela fica pendente.

**Exemplo em código:**

```cpp
namespace rv = std::views;
for (int x : v | rv::filter(par)
               | rv::transform(quadrado)
               | rv::take(3))
    std::cout << x;
```

Nível: intermediário
Fonte: C++ High Performance, 2ª ed., Andrist e Sehr, p. 23 do PDF

## O que é uma arena de memória (alocador em região)?

**Ideia:** Um bloco pré-alocado do qual se distribuem pedaços avançando um ponteiro, liberando tudo de uma vez.

**Como funciona:**

Alocar vira uma soma, sem busca por blocos livres nem trava. Os objetos ficam próximos, o que ajuda o cache. Em C++17, std::pmr::monotonic_buffer_resource faz isso.

**Para que serve:**

- muitas alocações pequenas e curtas
- processamento por quadro ou por requisição
- evitar fragmentação

**Atenção:** A arena monotônica não reaproveita memória liberada individualmente.

**Exemplo em código:**

```cpp
std::array<std::byte, 4096> buf;
std::pmr::monotonic_buffer_resource arena{
    buf.data(), buf.size()};
std::pmr::vector<int> v{&arena};
v.push_back(42);
```

Nível: avançado
Fonte: C++ High Performance, 2ª ed., Andrist e Sehr, p. 257 do PDF

## Qual a diferença entre constexpr e consteval?

**Ideia:** Uma função **constexpr** pode rodar na compilação ou na execução; uma **consteval** só na compilação.

**Como funciona:**

Calcular na compilação elimina custo em execução e transforma certos erros em erros de compilação. consteval, do C++20, declara uma função imediata.

**Para que serve:**

- tabelas pré-calculadas
- validar constantes
- hashes de strings fixas

**Atenção:** constexpr sozinho não garante avaliação na compilação; o contexto precisa exigir um valor constante.

**Exemplo em código:**

```cpp
consteval int quadrado(int x) { return x * x; }
constexpr int a = quadrado(8);  // 64
// int n = ler(); quadrado(n);  // erro
```

Nível: avançado
Fonte: C++ High Performance, 2ª ed., Andrist e Sehr, p. 277 do PDF

## O que é uma coroutine em C++20?

**Ideia:** É uma função que pode **suspender** e ser retomada depois, preservando as variáveis locais.

**Como funciona:**

Usa co_await, co_yield ou co_return. O compilador gera um quadro com o estado, e o tipo de retorno define o comportamento por meio do promise_type. A biblioteca padrão traz só a base, e o C++23 acrescentou std::generator.

**Para que serve:**

- geradores
- E/S assíncrona sem callbacks
- pipelines preguiçosos

**Atenção:** Referências para temporários podem ficar pendentes depois da primeira suspensão.

**Exemplo em código:**

```cpp
std::generator<int> pares() {   // C++23
    for (int i = 0;; i += 2) co_yield i;
}
```

Nível: avançado
Fonte: C++ High Performance, 2ª ed., Andrist e Sehr, p. 469 do PDF

## Como paralelizar algoritmos da STL?

**Ideia:** Desde o C++17, muitos algoritmos aceitam uma **política de execução** como primeiro argumento.

**Como funciona:**

seq roda em sequência, par permite várias threads e par_unseq permite também vetorização. O ganho depende do tamanho da entrada e do custo por elemento.

**Para que serve:**

- ordenar muitos dados
- transformações independentes
- reduções

**Matemática:**

$$S(p) = \frac{1}{(1-f) + f/p}$$

Lei de Amdahl; f: fração paralelizável; p: número de núcleos.

**Exemplo numérico:**

Com 90% paralelizável em 8 núcleos, o ganho máximo é cerca de 4,7 vezes.

**Gráfico:**

![A parte sequencial limita o ganho.](../img/amdahl.png)

*A parte sequencial limita o ganho.*

**Atenção:** O código passado não pode ter corridas de dados; em par_unseq também não pode usar mutex.

**Exemplo em código:**

```cpp
std::sort(std::execution::par, v.begin(), v.end());
```

Nível: intermediário
Fonte: C++ High Performance, 2ª ed., Andrist e Sehr, p. 493 do PDF
