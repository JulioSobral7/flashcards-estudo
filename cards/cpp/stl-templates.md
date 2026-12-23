# C++ > STL e templates

## Quando usar std::vector e quando usar std::list?

**Ideia:** vector guarda elementos em memória contígua, com acesso por índice em O(1). list é duplamente encadeada e insere ou remove em O(1) quando já se tem o iterador.

**Para que serve:**

- vector como escolha padrão
- list quando iteradores precisam continuar válidos
- medir antes de trocar

**Atenção:** Pela localidade de cache, vector costuma ser mais rápido mesmo com inserções no meio.

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/container

## Qual a diferença entre std::map e std::unordered_map?

**Ideia:** map mantém as chaves ordenadas em uma árvore, com operações em O(log n). unordered_map usa hash, com O(1) em média.

**Para que serve:**

- map para percorrer em ordem ou buscar intervalos
- unordered_map para busca rápida por chave
- chaves próprias exigem comparador ou hash

**Atenção:** No pior caso, unordered_map é O(n).

**Exemplo:**

```cpp
std::unordered_map<std::string, int> idade;
idade["ana"] = 30;
if (idade.count("ana")) std::cout << idade["ana"];
```

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/container/unordered_map

## O que é invalidação de iteradores?

**Ideia:** Algumas operações em um contêiner tornam inválidos iteradores, ponteiros e referências antigos. Usá-los depois é comportamento indefinido.

**Para que serve:**

- apagar elementos em laços
- guardar referências com segurança
- usar reserve quando o tamanho é conhecido

**Atenção:** push_back em vector pode realocar e invalidar tudo.

**Exemplo:**

```cpp
for (auto it = v.begin(); it != v.end(); ) {
    if (*it % 2 == 0) it = v.erase(it);
    else ++it;
}
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/container

## O que é uma expressão lambda?

**Ideia:** É uma função anônima definida no próprio local de uso. Os colchetes definem quais variáveis externas ela captura, por cópia ou referência.

**Para que serve:**

- critérios de ordenação
- callbacks
- tarefas para threads

**Atenção:** Capturar por referência e guardar a lambda pode deixar referência pendente.

**Exemplo:**

```cpp
int limite = 5;
auto n = std::count_if(v.begin(), v.end(),
    [limite](int x) { return x > limite; });
```

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/lambda

## Por que preferir os algoritmos da STL a laços manuais?

**Ideia:** Os algoritmos de `<algorithm>` expressam a intenção pelo nome e já tratam os casos de borda. Trabalham com intervalos de iteradores.

**Para que serve:**

- ordenar e buscar
- filtrar e transformar
- somar ou contar elementos

**Atenção:** std::remove não apaga: move os elementos e exige erase depois.

**Exemplo:**

```cpp
std::sort(v.begin(), v.end());
v.erase(std::remove(v.begin(), v.end(), 0), v.end());
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/algorithm

## O que é um template e para que serve?

**Ideia:** É um molde para funções ou classes parametrizadas por tipos ou valores. O compilador gera uma versão para cada combinação usada.

**Para que serve:**

- contêineres genéricos
- funções que valem para vários tipos
- polimorfismo em tempo de compilação

**Atenção:** A definição normalmente precisa estar no header.

**Exemplo:**

```cpp
template <typename T>
T maior(T a, T b) {
    return a < b ? b : a;
}
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/templates

## O que são concepts (C++20)?

**Ideia:** São requisitos nomeados sobre parâmetros de template, verificados em tempo de compilação. Tornam os erros mais claros.

**Para que serve:**

- restringir tipos aceitos
- escolher sobrecargas
- documentar o que o template exige

**Atenção:** Antes do C++20, o mesmo era feito com SFINAE, bem menos legível.

**Exemplo:**

```cpp
template <std::integral T>
T dobro(T x) { return x * 2; }
```

Nível: avançado
Fonte: https://en.cppreference.com/w/cpp/language/constraints

## Para que serve std::optional?

**Ideia:** Representa um valor que pode ou não existir, sem usar ponteiro nem valor especial.

**Para que serve:**

- retorno de buscas
- parâmetros e campos opcionais
- evitar códigos como -1

**Atenção:** Acessar com * um optional vazio é comportamento indefinido; value() lança exceção.

**Exemplo:**

```cpp
std::optional<int> achar(bool ok) {
    if (ok) return 42;
    return std::nullopt;
}
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/utility/optional
