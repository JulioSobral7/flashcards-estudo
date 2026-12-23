# Algoritmos > Fundamentos

## O que é um invariante de laço e como prova que um algoritmo está correto?

**Ideia:** É uma afirmação verdadeira no começo de **cada iteração** do laço.

**Como funciona:**

A prova tem três partes. Inicialização: vale antes da primeira iteração. Manutenção: se vale antes de uma iteração, continua valendo antes da próxima. Término: quando o laço acaba, o invariante, somado à condição de parada, mostra que o resultado está certo.

**Para que serve:**

- provar correção
- achar erros de limite
- documentar laços difíceis

**Atenção:** Testes mostram que há casos que funcionam; o invariante argumenta sobre todos.

**Exemplo em código:**

```python
maior = v[0]
for i in range(1, len(v)):
    # invariante: maior é o máximo de v[0:i]
    if v[i] > maior:
        maior = v[i]
```

Nível: intermediário
Fonte: Algorithms Unlocked, Thomas H. Cormen, p. 36 do PDF

## Como funciona a busca binária?

**Ideia:** Em um array **ordenado**, compara com o elemento do meio e descarta a metade que não pode conter o valor.

**Como funciona:**

Cada comparação reduz o trecho pela metade, então o número de passos cresce com o logaritmo do tamanho.

**Para que serve:**

- busca em dados ordenados
- achar a primeira posição que satisfaz uma condição
- depurar por bisseção

**Matemática:**

$$T(n) = T(n/2) + \Theta(1) = \Theta(\lg n)$$

N: número de elementos.

**Exemplo numérico:**

Com 1.000.000 de elementos bastam cerca de 20 comparações; a busca linear pode precisar de 1.000.000.

**Gráfico:**

![Passos no pior caso: linear contra binária.](../img/busca-logaritmica.png)

*Passos no pior caso: linear contra binária.*

**Atenção:** Sem ordenação o resultado é errado; ordenar só para uma busca custa mais que a busca linear.

**Exemplo em código:**

```python
ini, fim = 0, len(v) - 1
while ini <= fim:
    meio = (ini + fim) // 2
    if v[meio] == x: break
    if v[meio] < x: ini = meio + 1
    else: fim = meio - 1
```

Nível: básico
Fonte: Algorithms Unlocked, Thomas H. Cormen, p. 43 do PDF

## Como o counting sort ordena sem comparar elementos?

**Ideia:** **Conta** quantas vezes cada chave aparece e usa as contagens para calcular a posição final de cada elemento.

**Como funciona:**

Primeiro conta as ocorrências; depois acumula as contagens, o que indica onde termina cada chave; por fim percorre a entrada de trás para frente e coloca cada item no lugar. Assim a ordenação é **estável**.

**Para que serve:**

- chaves inteiras em um intervalo pequeno
- etapa do radix sort
- notas, idades, bytes

**Matemática:**

$$T(n) = \Theta(n + m)$$

N: elementos; m: tamanho do intervalo das chaves.

**Exemplo numérico:**

Para (2, 0, 2, 1): contagens (1, 1, 2), acumuladas (1, 2, 4), saída (0, 1, 2, 2).

**Atenção:** O limite inferior n lg n vale para ordenação por comparação, e aqui não há comparação. Com m muito grande, a memória inviabiliza.

Nível: intermediário
Fonte: Algorithms Unlocked, Thomas H. Cormen, p. 83 do PDF

## O que é ordenação topológica?

**Ideia:** É uma ordem linear dos vértices de um **grafo acíclico dirigido** em que toda aresta aponta para a frente.

**Como funciona:**

Começa pelos vértices sem dependências, remove-os e repete. Cada vez que um vértice sai, o grau de entrada dos vizinhos diminui.

**Para que serve:**

- ordem de compilação
- pré-requisitos de disciplinas
- pipelines de tarefas

**Matemática:**

$$T = \Theta(V + E)$$

V: vértices; E: arestas.

**Exemplo numérico:**

Com A antes de C, B antes de C e C antes de D, tanto A, B, C, D quanto B, A, C, D são válidas.

**Atenção:** Se houver ciclo, não existe ordenação; isso serve para detectar dependência circular.

Nível: intermediário
Fonte: Algorithms Unlocked, Thomas H. Cormen, p. 90 do PDF

## Como funciona a criptografia RSA?

**Ideia:** É um sistema de **chave pública**: qualquer um cifra com a chave pública, e só o dono da privada decifra.

**Como funciona:**

Escolhem-se dois primos grandes p e q, calcula-se n = pq e φ = (p − 1)(q − 1), toma-se um e coprimo com φ e acha-se d, o inverso de e módulo φ. A segurança se apoia na dificuldade de fatorar n.

**Para que serve:**

- troca de chaves
- assinaturas digitais
- certificados

**Matemática:**

$$c = m^e \bmod n, \qquad m = c^d \bmod n$$

M: mensagem; c: texto cifrado; (e, n): chave pública; d: chave privada.

$$e \cdot d \equiv 1 \pmod{\varphi(n)}$$

Relação entre os expoentes.

**Exemplo numérico:**

Com p = 3 e q = 11: n = 33, φ = 20, e = 3, d = 7. A mensagem 4 vira 31, e 31 elevado a 7 módulo 33 volta a 4.

**Atenção:** Na prática usa-se padding (como OAEP) e chaves de 2048 bits ou mais; RSA puro é inseguro.

Nível: avançado
Fonte: Algorithms Unlocked, Thomas H. Cormen, p. 161 do PDF

## O que significa um problema ser NP-completo?

**Ideia:** Está em **NP** (uma solução pode ser verificada em tempo polinomial) e todo problema de NP pode ser reduzido a ele.

**Como funciona:**

Se um único problema NP-completo tiver algoritmo polinomial, todos os de NP terão. Ninguém encontrou um nem provou que não existe: é a questão P versus NP.

**Para que serve:**

- reconhecer quando buscar aproximação ou heurística
- justificar limites a um cliente
- modelar com solvers

**Matemática:**

$$A \le_p B \text{ e } B \in P \Rightarrow A \in P$$

A ≤p B: A se reduz a B em tempo polinomial.

**Exemplo numérico:**

Verificar se um roteiro de cidades tem custo até K é rápido; achar esse roteiro pode exigir testar muitas ordens (20 cidades: cerca de 6 × 10¹⁶ rotas).

**Atenção:** NP não significa “não polinomial”. Instâncias pequenas ou especiais podem ser resolvidas bem.

Nível: avançado
Fonte: Algorithms Unlocked, Thomas H. Cormen, p. 199 do PDF
