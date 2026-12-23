# Flashcard ideal

Define a estrutura e o nível de detalhe de cada card. A referência é o card de [convolução](../cards/visao-computacional/filtros-convolucao-bordas.md).

## Estrutura

Nesta ordem. As seções opcionais só entram quando ajudam a entender.

| # | Seção | Obrigatória? | O que colocar | Tamanho |
|---|---|---|---|---|
| 1 | Pergunta | sim | O conceito e, se couber, "para que serve" ou "quando usar" | 1 frase |
| 2 | Ideia | sim | Explicação intuitiva, sem fórmula | 2 a 3 frases |
| 3 | Para que serve | sim | Usos práticos, em lista | 3 a 5 itens curtos |
| 4 | Matemática | opcional | Fórmula e o significado de cada símbolo | até 2 fórmulas |
| 5 | Atenção | opcional | Pegadinha ou diferença para um conceito parecido | 1 a 2 frases |
| 6 | Exemplo de código | opcional | Trecho mínimo com a operação principal | até 10 linhas |
| 7 | Gráfico | opcional | Antes e depois, ou comparação visual | 1 imagem, até 3 painéis |
| 8 | Nível e fonte | sim | básico, intermediário ou avançado, e um link ou livro | 2 linhas |

## Cards técnicos com matemática

Quando o assunto envolve matemática (comum em IA e visão computacional), o card é mais completo. Nesta ordem:

1. **Ideia:** a intuição em 1 a 2 frases.
2. **Como funciona:** 1 a 3 parágrafos com o mecanismo e quando usar.
3. **Para que serve:** 3 a 5 itens.
4. **Matemática:** as fórmulas necessárias (obrigatório), cada símbolo explicado.
5. **Exemplo numérico:** uma conta pequena que dá para conferir à mão (obrigatório).
6. **Gráfico:** obrigatório quando houver algo para visualizar, com legenda. Gerado por `scripts/gerar_graficos.py`.
7. **Atenção**, **código**, **nível e fonte**, como nos demais.

Os limites de tamanho da tabela acima valem para os cards não técnicos.

## Nível de detalhe

- O card responde **uma pergunta**. Outra pergunta vira outro card.
- Nos cards técnicos a leitura pode levar 3 minutos.
- A seção **Ideia** deve bastar para responder de memória. O restante serve para aprofundar.
- A leitura da resposta deve levar cerca de 1 minuto.
- Não incluir demonstrações, história do conceito nem todas as variações.
- Usar o termo técnico em **negrito** ou *itálico* na primeira vez que ele aparecer.

## Fórmulas

- Cada fórmula em **uma única linha**, em LaTeX (`$$ ... $$`).
- Explicar todos os símbolos principais logo depois.
- Se existirem formas contínua e discreta, dizer qual é usada na prática.

## Código

- Somente o necessário para mostrar o conceito.
- Comentários curtos, em linha própria quando forem longos.
- Testar antes de publicar.
- Quando houver gráfico, ele é gerado por um script em `scripts/`.

## Esqueleto

O modelo em branco está em [card.md](card.md).
