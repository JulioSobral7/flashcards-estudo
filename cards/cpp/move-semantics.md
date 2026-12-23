# C++ > Move semantics

## O que é move semantics e para que serve?

**Ideia:** Permite transferir os recursos de um objeto que não será mais usado, em vez de copiá-los. Um vector movido entrega seu buffer sem copiar os elementos.

**Para que serve:**

- retornar objetos grandes
- inserir em contêineres sem cópia
- tipos que só podem ser movidos, como unique_ptr

**Atenção:** O objeto de origem continua válido, mas em estado não especificado.

**Exemplo:**

```cpp
std::vector<int> a(1000, 1);
std::vector<int> b = std::move(a);  // sem cópia
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/move_constructor

## O que são lvalues e rvalues?

**Ideia:** Um lvalue tem identidade e pode ter o endereço tomado, como uma variável. Um rvalue é um temporário ou um valor que pode ser movido.

**Para que serve:**

- entender sobrecargas com &&
- saber quando há cópia ou movimentação
- ler mensagens do compilador

**Atenção:** Uma variável do tipo T&&, quando usada pelo nome, é um lvalue.

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/value_category

## O que std::move realmente faz?

**Ideia:** std::move não move nada: é uma conversão para rvalue. Quem move é o construtor ou operador que recebe esse rvalue.

**Para que serve:**

- transferir posse de unique_ptr
- mover para um contêiner
- implementar construtores eficientes

**Atenção:** std::move em um objeto const resulta em cópia.

**Exemplo:**

```cpp
std::string s = "texto longo";
v.push_back(std::move(s));  // não use o valor antigo de s
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/utility/move

## Por que marcar o construtor de movimentação como noexcept?

**Ideia:** Ao realocar, std::vector só move os elementos se a movimentação não lançar exceção; caso contrário, copia para preservar as garantias.

**Para que serve:**

- desempenho em contêineres
- documentar garantias de exceção
- classes que são donas de buffers

**Atenção:** Sem noexcept, o código funciona, mas pode copiar sem você perceber.

**Exemplo:**

```cpp
struct Buffer {
    Buffer(Buffer&&) noexcept = default;
};
```

Nível: avançado
Fonte: https://en.cppreference.com/w/cpp/utility/move_if_noexcept

## O que é copy elision (RVO)?

**Ideia:** O compilador constrói o valor retornado diretamente no destino, sem cópia nem movimentação. Desde o C++17 isso é obrigatório para temporários (prvalues).

**Para que serve:**

- retornar por valor sem custo
- simplificar APIs
- evitar parâmetros de saída

**Atenção:** Escrever return std::move(local) impede a elisão.

Nível: avançado
Fonte: https://en.cppreference.com/w/cpp/language/copy_elision
