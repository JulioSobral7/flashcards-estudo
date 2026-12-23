# Flashcards de Estudo

Flashcards para revisão pessoal de programação e IA.

**Status:** início do piloto. O andamento está no [CHECKLIST.md](CHECKLIST.md).

**Página:** https://juliosobral7.github.io/flashcards-estudo/

## Objetivo

Revisar conceitos com perguntas curtas e repetição espaçada, para lembrar e explicar cada assunto sem consulta.

## Temas

| Tema | Subtópicos | Meta inicial |
|---|---|---|
| C++ | Ponteiros e referências, memória e RAII, smart pointers, OOP, STL, templates, move semantics, concorrência | 40 |
| C# | Tipos de valor e referência, OOP e interfaces, coleções, LINQ, async/await, garbage collector, delegates e eventos, .NET | 40 |
| IA | Tipos de aprendizado, métricas, overfitting e regularização, redes neurais, backpropagation, transformers e LLMs | 40 |
| Visão computacional | Imagem digital e espaços de cor, filtros e convolução, bordas, features, CNNs, detecção e segmentação, OpenCV | 30 |
| API REST | HTTP (métodos e status), recursos e rotas, idempotência, autenticação, versionamento, paginação, erros, boas práticas | 30 |

As metas são um ponto de partida (180 cards no total). Temas novos, como Git, SQL, estruturas de dados ou redes, podem entrar depois.

## Dentro do escopo

- Cards em Markdown, versionados no Git, um arquivo por subtópico
- Um script para exportar os cards para o [Anki](https://apps.ankiweb.net/), que cuida da repetição espaçada no computador e no celular

## Fora do escopo (por enquanto)

- Aplicativo ou site próprio de revisão
- Algoritmo próprio de repetição espaçada
- Contas, sincronização ou uso por outras pessoas

## Estrutura planejada

```
flashcards-estudo/
├── README.md
├── CHECKLIST.md
├── modelos/
│   └── card.md
├── cards/
│   ├── cpp/
│   ├── csharp/
│   ├── ia/
│   ├── visao-computacional/
│   └── api-rest/
└── scripts/
    └── exportar_anki.py
```

## Formato proposto de um card

```markdown
## Pergunta objetiva?

Resposta curta, de 1 a 4 linhas, com um exemplo de código se ajudar.

Nível: básico | intermediário | avançado
Fonte: link ou livro
```

## Regras para escrever cards

- Uma ideia por card
- Perguntar "por quê" e "quando usar", não só "o que é"
- Escrever a resposta com as próprias palavras
- Conferir o conteúdo em uma fonte confiável
