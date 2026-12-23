# Algoritmos > Análise e estruturas

## Para que serve o teorema mestre?

**Ideia:** Resolve recorrências de algoritmos de **divisão e conquista** sem expandi-las.

**Como funciona:**

Compara o custo de combinar, f(n), com n elevado a log de a na base b, que representa o total das folhas. Vence o maior; no empate, aparece um fator lg n. Há uma folga polinomial exigida e uma condição de regularidade no terceiro caso.

**Para que serve:**

- merge sort
- busca binária
- algoritmo de Strassen

**Matemática:**

$$T(n) = a\,T(n/b) + f(n)$$

A: número de subproblemas; b: fator de redução; f(n): custo de dividir e combinar.

$$f(n) = \Theta(n^{\log_b a}) \Rightarrow T(n) = \Theta(n^{\log_b a} \lg n)$$

Caso do empate.

**Exemplo numérico:**

No merge sort, a = 2, b = 2 e f(n) = n: n elevado a 1 empata com f, logo Θ(n lg n). Strassen tem a = 7, b = 2: Θ(n^2,81).

**Gráfico:**

![Crescimento das complexidades mais comuns (escala logarítmica).](../img/crescimento.png)

*Crescimento das complexidades mais comuns (escala logarítmica).*

**Atenção:** Não cobre toda recorrência, por exemplo subproblemas de tamanhos diferentes.

Nível: avançado
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 118 do PDF

## Como um heap implementa uma fila de prioridade?

**Ideia:** Um **max-heap** é uma árvore binária quase completa, guardada em um array, em que cada pai é maior ou igual aos filhos.

**Como funciona:**

A raiz é o maior. Para removê-la, move-se o último elemento para o topo e ele desce, trocando com o maior filho. Para inserir, o elemento entra no fim e sobe.

**Para que serve:**

- filas de prioridade
- heapsort
- os k maiores de um fluxo

**Matemática:**

$$\text{filhos de } i: 2i \text{ e } 2i+1, \qquad \text{pai}: \lfloor i/2 \rfloor$$

Índices a partir de 1.

**Exemplo numérico:**

No array (16, 14, 10, 8, 7), os filhos da posição 2 (valor 14) são os valores 8 e 7.

**Atenção:** Inserir e remover custam O(lg n); consultar o máximo, O(1). O heap não está totalmente ordenado.

**Exemplo em código:**

```python
import heapq
h = []
heapq.heappush(h, 5); heapq.heappush(h, 1)
print(heapq.heappop(h))  # 1 (min-heap)
```

Nível: intermediário
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 181 do PDF

## Por que o quicksort é rápido na prática apesar do pior caso quadrático?

**Ideia:** Particiona em torno de um **pivô** e ordena as duas partes no próprio array.

**Como funciona:**

Com partições razoavelmente equilibradas, há cerca de lg n níveis, cada um custando n. Os fatores constantes são pequenos e o acesso à memória é sequencial. Sortear o pivô torna o pior caso muito improvável.

**Para que serve:**

- ordenação geral em memória
- seleção do k-ésimo (quickselect)
- base de introsort

**Matemática:**

$$E[T(n)] = \Theta(n \lg n), \qquad T_{\text{pior}}(n) = \Theta(n^2)$$

N: tamanho do array.

**Exemplo numérico:**

Se o pivô for sempre o menor, são 999 + 998 + … comparações para n = 1000, cerca de 500 mil, contra uns 10 mil no caso típico.

**Gráfico:**

![n lg n contra n² (escala logarítmica).](../img/crescimento.png)

*n lg n contra n² (escala logarítmica).*

**Atenção:** Não é estável. Pivô fixo em dados já ordenados cai no pior caso.

Nível: intermediário
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 191 do PDF

## Quando um problema pede programação dinâmica?

**Ideia:** Quando tem **subestrutura ótima** e **subproblemas sobrepostos**: os mesmos cálculos se repetem.

**Como funciona:**

Guarda-se a solução de cada subproblema, de cima para baixo com memoização ou de baixo para cima com tabela. O tempo passa a ser o número de subproblemas vezes o custo de cada um.

**Para que serve:**

- corte de barras
- maior subsequência comum
- distância de edição

**Matemática:**

$$r_n = \max_{1 \le i \le n} \left(p_i + r_{n-i}\right), \qquad r_0 = 0$$

Rn: melhor receita para comprimento n; pi: preço do pedaço de tamanho i.

**Exemplo numérico:**

Com preços 1, 5, 8 e 9 para tamanhos 1 a 4, r4 = 10: dois pedaços de tamanho 2.

**Atenção:** Se os subproblemas não se repetem, é divisão e conquista.

**Exemplo em código:**

```python
from functools import cache
@cache
def r(n):
    return max((p[i] + r(n - i) for i in range(1, n + 1)), default=0)
```

Nível: intermediário
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 381 do PDF

## Quando um algoritmo guloso é correto?

**Ideia:** Quando vale a **propriedade da escolha gulosa**: a melhor escolha local faz parte de uma solução ótima global.

**Como funciona:**

Além disso é preciso subestrutura ótima. A prova costuma mostrar que qualquer solução ótima pode ser trocada por outra que começa com a escolha gulosa.

**Para que serve:**

- seleção de atividades
- códigos de Huffman
- árvore geradora mínima

**Exemplo:**

Moedas 1, 3 e 4 para somar 6: o guloso dá 4 + 1 + 1 (três moedas), mas o ótimo é 3 + 3.

**Atenção:** Sem prova, um guloso é só uma heurística.

Nível: intermediário
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 445 do PDF

## O que é análise amortizada?

**Ideia:** É o custo **médio por operação** em uma sequência, garantido no pior caso, sem usar probabilidade.

**Como funciona:**

Algumas operações são caras, mas raras. No array dinâmico que dobra de tamanho, uma inserção às vezes copia tudo, porém o total de cópias em n inserções fica abaixo de 2n.

**Para que serve:**

- std::vector e List<T>
- pilhas com multipop
- estruturas de conjuntos disjuntos

**Matemática:**

$$\sum_{i=1}^{n} c_i \le n + \sum_{j=0}^{\lfloor \lg n \rfloor} 2^j < 3n$$

Ci: custo da i-ésima inserção.

**Exemplo numérico:**

Em 1000 inserções há no máximo 1023 cópias, menos de 3 operações por inserção em média.

**Gráfico:**

![Custo de cada inserção em um array que dobra.](../img/amortizado.png)

*Custo de cada inserção em um array que dobra.*

**Atenção:** Amortizado não é o mesmo que caso médio: não depende da distribuição das entradas.

Nível: avançado
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 472 do PDF

## Como funciona o algoritmo de Dijkstra?

**Ideia:** Encontra os **menores caminhos** de uma origem, em grafos com pesos não negativos.

**Como funciona:**

Mantém uma estimativa de distância para cada vértice. A cada passo fecha o vértice aberto de menor estimativa e **relaxa** suas arestas, atualizando os vizinhos.

**Para que serve:**

- rotas em mapas
- roteamento de redes
- custo mínimo em jogos

**Matemática:**

$$d[v] \leftarrow \min\left(d[v],\; d[u] + w(u,v)\right)$$

D: distância estimada; w: peso da aresta.

**Exemplo numérico:**

Arestas A→B = 4, A→C = 1 e C→B = 2: a distância até B cai de 4 para 3.

**Atenção:** Com peso negativo pode dar resposta errada; use Bellman-Ford.

Nível: intermediário
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 680 do PDF

## Por que uma árvore rubro-negra garante operações O(lg n)?

**Ideia:** É uma árvore de busca com uma **cor** por nó e regras que impedem que um caminho fique muito mais longo que outro.

**Como funciona:**

A raiz é preta, nó vermelho não tem filho vermelho e todo caminho até as folhas tem o mesmo número de pretos. Inserções e remoções restauram as regras com recolorações e rotações.

**Para que serve:**

- std::map e std::set em implementações comuns
- SortedDictionary no .NET
- índices em memória

**Matemática:**

$$h \le 2\lg(n+1)$$

H: altura; n: número de nós internos.

**Exemplo numérico:**

Com um milhão de nós, a altura é no máximo cerca de 40; uma árvore degenerada teria um milhão.

**Gráfico:**

![Limite de altura contra o caso degenerado.](../img/altura-arvore.png)

*Limite de altura contra o caso degenerado.*

**Atenção:** É menos rigidamente balanceada que a AVL, e em troca faz menos rotações.

Nível: avançado
Fonte: Introduction to Algorithms, 3ª ed., Cormen et al., p. 332 do PDF
