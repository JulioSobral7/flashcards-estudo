# C++ > Orientação a objetos

## Qual a diferença entre class e struct em C++?

**Ideia:** A única diferença é o acesso padrão: em class, membros e herança são privados; em struct, públicos.

**Para que serve:**

- struct para agregados de dados
- class para tipos com invariantes
- ler código existente

**Atenção:** Uma struct pode ter construtores, métodos e herança.

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/classes

## Como funciona o polimorfismo com funções virtuais?

**Ideia:** Uma função virtual é resolvida em tempo de execução pelo tipo real do objeto. A implementação comum usa uma tabela de funções virtuais (vtable).

**Para que serve:**

- tratar tipos diferentes por uma interface
- plugins e estratégias
- injetar dependências em testes

**Atenção:** Só há polimorfismo por ponteiro ou referência; por valor ocorre fatiamento.

**Exemplo:**

```cpp
struct Forma  { virtual double area() const = 0; };
struct Quadrado : Forma {
    double l = 2;
    double area() const override { return l * l; }
};
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/virtual

## Por que a classe base precisa de destrutor virtual?

**Ideia:** Ao destruir um objeto derivado por um ponteiro da base, o destrutor precisa ser virtual para chamar o da derivada.

**Para que serve:**

- evitar vazamentos
- usar unique_ptr com a base
- projetar hierarquias seguras

**Atenção:** Sem ele, o delete pela base é comportamento indefinido.

**Exemplo:**

```cpp
struct Base { virtual ~Base() = default; };
struct Derivada : Base { std::vector<int> dados; };
std::unique_ptr<Base> p = std::make_unique<Derivada>();
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/destructor

## O que é uma classe abstrata?

**Ideia:** É uma classe com pelo menos uma função virtual pura. Não pode ser instanciada e define um contrato para as derivadas.

**Para que serve:**

- definir interfaces
- separar contrato de implementação
- criar pontos de extensão

**Atenção:** A derivada que não implementar todas as funções puras também é abstrata.

**Exemplo:**

```cpp
struct Logger {
    virtual void log(const std::string& msg) = 0;
    virtual ~Logger() = default;
};
```

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/abstract_class

## Para que servem override e final?

**Ideia:** override faz o compilador verificar que o método realmente sobrescreve um da base. final impede nova sobrescrita ou herança.

**Para que serve:**

- pegar erros de assinatura
- documentar a intenção
- fechar uma hierarquia

**Atenção:** Sem override, um const esquecido cria um método novo sem aviso de erro.

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/override

## O que é object slicing (fatiamento)?

**Ideia:** Ocorre quando um objeto derivado é copiado para uma variável do tipo base. A parte derivada é descartada.

**Para que serve:**

- entender polimorfismo que não funciona
- guardar ponteiros em contêineres
- receber bases por referência

**Atenção:** `std::vector<Base>` fatia tudo; use `std::vector<std::unique_ptr<Base>>`.

Nível: intermediário
Fonte: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Res-slice

## Quando preferir composição em vez de herança?

**Ideia:** Herança expressa "é um"; composição expressa "tem um". A composição acopla menos, porque depende só da interface pública da peça usada.

**Para que serve:**

- reaproveitar código sem criar hierarquias
- trocar partes em tempo de execução
- evitar herança múltipla complexa

**Atenção:** Herdar só para reaproveitar um método costuma quebrar a substituição da base pela derivada.

Nível: intermediário
Fonte: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rh-kind
