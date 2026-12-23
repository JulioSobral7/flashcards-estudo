# C++ > Memória, RAII e smart pointers

## Qual a diferença entre stack e heap?

**Ideia:** A stack guarda variáveis locais e é liberada automaticamente ao sair do escopo. O heap guarda objetos alocados dinamicamente, que vivem até serem liberados.

**Para que serve:**

- escolher onde alocar
- entender estouro de pilha
- controlar o tempo de vida de objetos

**Atenção:** O padrão fala em armazenamento automático e dinâmico; stack e heap são a implementação usual.

**Exemplo:**

```cpp
int a = 1;                           // automático
auto b = std::make_unique<int>(2);   // dinâmico
```

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/storage_duration

## O que é RAII e quando usar?

**Ideia:** Resource Acquisition Is Initialization: o recurso é adquirido no construtor e liberado no destrutor. O escopo do objeto controla o recurso, mesmo se houver exceção.

**Para que serve:**

- memória com smart pointers
- travas com std::lock_guard
- arquivos e conexões

**Atenção:** Vale para qualquer recurso, não só memória.

**Exemplo:**

```cpp
std::mutex m;
void f() {
    std::lock_guard<std::mutex> trava(m);
    // ... destrava sozinho ao sair
}
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/raii

## O que é um vazamento de memória e como evitar?

**Ideia:** É memória alocada que nunca é liberada porque o programa perdeu o controle sobre ela. Em C++ moderno, evita-se deixando um objeto ser o dono do recurso.

**Para que serve:**

- preferir contêineres a new[]
- usar smart pointers
- detectar com AddressSanitizer ou Valgrind

**Atenção:** Uma exceção entre new e delete faz o delete ser pulado.

Nível: básico
Fonte: https://clang.llvm.org/docs/AddressSanitizer.html

## Qual a diferença entre delete e delete[]?

**Ideia:** delete libera um objeto criado com new; delete[] libera um array criado com new[] e destrói todos os elementos.

**Para que serve:**

- manter código legado
- entender erros de corrupção de memória
- justificar o uso de std::vector

**Atenção:** Misturar as formas é comportamento indefinido.

**Exemplo:**

```cpp
int* um = new int(5);
int* muitos = new int[10];
delete um;
delete[] muitos;
```

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/delete

## Quando usar std::unique_ptr?

**Ideia:** unique_ptr representa posse exclusiva: há um único dono, e o objeto é destruído junto com ele. Não pode ser copiado, apenas movido.

**Para que serve:**

- posse padrão de objetos no heap
- retorno de fábricas
- membros de classe com tempo de vida próprio

**Atenção:** Crie com std::make_unique e evite new explícito.

**Exemplo:**

```cpp
auto a = std::make_unique<int>(42);
auto b = std::move(a);   // a fica nulo
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/memory/unique_ptr

## Como funciona std::shared_ptr?

**Ideia:** Vários shared_ptr compartilham o mesmo objeto por meio de uma contagem de referências. O objeto é destruído quando o último dono desaparece.

**Para que serve:**

- posse compartilhada real
- objetos usados por várias tarefas
- grafos em que o tempo de vida não é claro

**Atenção:** A contagem é segura entre threads, mas o acesso ao objeto não é.

**Exemplo:**

```cpp
auto a = std::make_shared<int>(1);
auto b = a;
std::cout << a.use_count();  // 2
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/memory/shared_ptr

## Para que serve std::weak_ptr?

**Ideia:** weak_ptr observa um objeto de shared_ptr sem aumentar a contagem de donos. Para usar o objeto, é preciso chamar lock().

**Para que serve:**

- quebrar ciclos de referência
- caches
- observadores que não são donos

**Atenção:** Dois objetos que se apontam com shared_ptr nunca são destruídos.

**Exemplo:**

```cpp
std::weak_ptr<int> w;
auto s = std::make_shared<int>(7);
w = s;
if (auto p = w.lock()) std::cout << *p;
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/memory/weak_ptr

## O que são a Rule of Zero, Three e Five?

**Ideia:** Se a classe precisa declarar destrutor, cópia ou atribuição, provavelmente precisa dos três; com movimentação, são cinco. O ideal é não declarar nenhum e usar membros que já se gerenciam (Zero).

**Para que serve:**

- evitar liberação dupla
- projetar classes que são donas de recursos
- simplificar código

**Atenção:** Declarar um destrutor impede a geração implícita das operações de movimentação.

Nível: avançado
Fonte: https://en.cppreference.com/w/cpp/language/rule_of_three

## O que é comportamento indefinido (undefined behavior)?

**Ideia:** É uma operação para a qual o padrão não define o resultado. O compilador pode supor que ela nunca acontece e otimizar de formas inesperadas.

**Para que serve:**

- depurar erros que só aparecem em release
- entender acesso fora dos limites
- usar sanitizers

**Atenção:** Um programa que parece funcionar pode ainda assim ter comportamento indefinido.

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/ub
