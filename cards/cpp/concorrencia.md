# C++ > Concorrência

## O que é uma condição de corrida (data race)?

**Ideia:** Ocorre quando duas threads acessam o mesmo dado ao mesmo tempo, ao menos uma escreve e não há sincronização. Em C++, é comportamento indefinido.

**Para que serve:**

- proteger dados com mutex
- usar atomic em contadores
- detectar com ThreadSanitizer

**Atenção:** ++x não é uma operação indivisível.

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/multithread

## Quando usar mutex e quando usar atomic?

**Ideia:** mutex protege um trecho que mexe em um ou mais dados. atomic torna indivisíveis operações sobre um único valor.

**Para que serve:**

- atomic para contadores e flags
- mutex para manter invariantes entre variáveis
- lock_guard para não esquecer de destravar

**Atenção:** Vários atomics não tornam a sequência entre eles atômica.

**Exemplo:**

```cpp
std::atomic<int> total{0};
void somar() { ++total; }
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/atomic/atomic

## O que é deadlock e como evitar?

**Ideia:** Duas ou mais threads ficam esperando, cada uma, um recurso preso pela outra. Nenhuma avança.

**Para que serve:**

- travar mutexes sempre na mesma ordem
- usar std::scoped_lock para vários
- segurar travas pelo menor tempo

**Atenção:** Chamar código externo com uma trava ativa é uma fonte comum.

**Exemplo:**

```cpp
void transferir() {
    std::scoped_lock trava(mutex_a, mutex_b);
    // mexe nos dois recursos
}
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/thread/scoped_lock

## Qual a diferença entre std::thread e std::async?

**Ideia:** std::thread cria uma thread que precisa de join ou detach. std::async executa uma tarefa e devolve um future com o resultado ou a exceção.

**Para que serve:**

- async para obter um resultado
- thread para trabalho de longa duração
- jthread (C++20) para join automático

**Atenção:** Destruir um std::thread ainda joinable encerra o programa.

**Exemplo:**

```cpp
auto f = std::async(std::launch::async, [] { return 6 * 7; });
std::cout << f.get();  // 42
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/thread/async
