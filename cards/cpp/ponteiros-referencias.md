# C++ > Ponteiros e referências

## Qual a diferença entre ponteiro e referência?

**Ideia:** Um ponteiro é uma variável que guarda um endereço e pode ser nulo ou reapontado. Uma referência é outro nome para um objeto que já existe e precisa ser inicializada.

**Para que serve:**

- passar objetos sem copiar (referência)
- representar algo que pode não existir (ponteiro)
- percorrer arrays e estruturas encadeadas

**Atenção:** Uma referência não pode ser reatribuída para outro objeto: atribuir a ela altera o objeto original.

**Exemplo:**

```cpp
int a = 1, b = 2;
int& r = a;
int* p = &a;
r = b;    // a passa a valer 2
p = &b;   // p agora aponta para b
```

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/reference

## Para que serve const em ponteiros e referências?

**Ideia:** const impede a modificação por aquele caminho. Em ponteiros, pode proteger o valor apontado, o próprio ponteiro ou ambos.

**Para que serve:**

- passar objetos grandes sem cópia e sem risco de alteração
- documentar a intenção na assinatura
- permitir que a função receba temporários

**Atenção:** Leia da direita para a esquerda: int* const é ponteiro constante; const int* aponta para inteiro constante.

**Exemplo:**

```cpp
void imprimir(const std::string& s);  // não copia nem altera
const int* p1;        // o valor não muda por p1
int* const p2 = &x;   // p2 não muda de alvo
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/cv

## O que é nullptr e por que usar no lugar de NULL?

**Ideia:** nullptr é o literal de ponteiro nulo do C++11, com tipo próprio (std::nullptr_t). NULL é uma macro que costuma ser um inteiro.

**Para que serve:**

- inicializar ponteiros
- escolher a sobrecarga correta
- deixar claro que o valor é um ponteiro

**Atenção:** Com sobrecargas f(int) e f(char*), f(NULL) pode chamar a versão int ou ser ambíguo.

Nível: básico
Fonte: https://en.cppreference.com/w/cpp/language/nullptr

## O que é um ponteiro pendente (dangling pointer)?

**Ideia:** É um ponteiro ou referência para um objeto que já foi destruído. Usá-lo é comportamento indefinido.

**Para que serve:**

- identificar falhas intermitentes
- revisar tempo de vida de objetos
- justificar o uso de smart pointers

**Atenção:** Retornar referência ou ponteiro para variável local é o caso clássico.

**Exemplo:**

```cpp
int& errado() {
    int x = 10;
    return x;   // x é destruído ao sair
}
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/lifetime

## Quando passar por valor, referência ou ponteiro?

**Ideia:** Passe por valor tipos pequenos ou quando a função precisa de uma cópia. Use const& para ler objetos grandes, & para modificar e ponteiro quando o argumento é opcional.

**Para que serve:**

- evitar cópias desnecessárias
- deixar clara a intenção
- permitir parâmetro ausente

**Atenção:** Um ponteiro cru em um parâmetro, em código moderno, normalmente significa que a função não é dona do objeto.

Nível: intermediário
Fonte: https://isocpp.github.io/CppCoreGuidelines/CppCoreGuidelines#Rf-conventional

## Como funciona a aritmética de ponteiros?

**Ideia:** Somar n a um ponteiro avança n elementos do tipo apontado, e não n bytes. Só é válida dentro do mesmo array, incluindo a posição logo após o fim.

**Para que serve:**

- percorrer buffers
- entender a relação entre arrays e ponteiros
- ler código de baixo nível

**Atenção:** Desreferenciar a posição após o último elemento é comportamento indefinido.

**Exemplo:**

```cpp
int v[3] = {10, 20, 30};
int* p = v;
std::cout << *(p + 2);  // 30, igual a v[2]
```

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/operator_arithmetic

## O que é o array decay (decaimento de array)?

**Ideia:** Na maioria das expressões, um array é convertido em ponteiro para o primeiro elemento. Com isso, a informação de tamanho se perde.

**Para que serve:**

- entender por que funções recebem ponteiro e tamanho
- evitar erros com sizeof
- preferir std::array e std::span

**Atenção:** Dentro de void f(int v[10]), sizeof(v) é o tamanho de um ponteiro.

Nível: intermediário
Fonte: https://en.cppreference.com/w/cpp/language/array
