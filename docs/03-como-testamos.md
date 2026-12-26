# Como testamos

Medir uma IA parece simples: faça perguntas e conte as certas. O difícil é não se enganar com a conta. Esta página mostra as armadilhas em que o projeto caiu ou quase caiu.

## Prova de ajuste e prova fechada

Pense num estudante que recebe a prova um dia antes, erra algumas questões, estuda exatamente aquelas e refaz a mesma prova. A nota sobe. Não dá para saber se ele aprendeu a matéria ou só aquela prova.

Com o Talos é igual:

- **Prova de ajuste:** perguntas que olhamos enquanto consertamos. Serve para achar defeito.
- **Prova fechada:** perguntas escritas à parte e usadas uma vez, no fim. Serve para saber a nota.

Depois que alguém olha os erros da prova fechada e conserta algo por causa deles, ela vira prova de ajuste. Para medir de novo, é preciso escrever outra.

## Por que 20 de 20 não vale

Nas contas, 20 perguntas inéditas deram **15 de 20** na primeira tentativa. Vimos os cinco erros, consertamos e repetimos as mesmas perguntas: 18 de 20 e, depois, **20 de 20**.

O 20 de 20 prova que aqueles cinco erros foram consertados. Não diz quantas o Talos acertaria em 20 perguntas novas. O número a contar para os outros é 15.

O mesmo aconteceu em outras partes:

| Parte | Depois do ajuste | Perguntas novas, primeira tentativa |
|---|---|---|
| Contas | 20 de 20 | 15 de 20 |
| Escolha do caminho | 60 de 60 | 28 de 40 |
| Conversa | 73 de 73 | 48 de 49 |

Na conversa, a nota se manteve no conjunto novo. Na escolha do caminho, despencou. Sem a segunda coluna, as duas pareceriam igualmente resolvidas.

## Amostra pequena

Numa prova de 20 perguntas, cada uma vale 5 pontos percentuais. Uma pergunta a mais ou a menos pode ser sorte.

Quantas são necessárias? Uma conta feita no planejamento dá a ideia:

| Se a mudança conserta | e estraga | são precisas cerca de |
|---|---|---|
| 15% das perguntas | 5% | 150 perguntas |
| 12% das perguntas | 2% | 110 perguntas |

Com 20 ou 54 perguntas, só um salto grande aparece: no mínimo 6 melhoras e nenhuma piora. As baterias deste diário são quase todas menores que 110. Por isso, diferenças pequenas são tratadas como empate.

## Teste repetido

Repetir ajuda, mas não aumenta a amostra. O Talos foi testado com a variação do modelo desligada, a chamada temperatura zero, e as respostas repetidas saíram quase sempre idênticas. Fazer 21 perguntas três vezes não é ter 63 perguntas. Continuam sendo 21.

Um caso mostra outro cuidado. Uma bateria de 23 fatos rodou três vezes durante o desenvolvimento:

| Rodada | Certas | Perguntas que falharam |
|---|---|---|
| 1 | 19 de 23 | Mona Lisa, maior oceano, maior montanha, telefone |
| 2 | 19 de 23 | as mesmas quatro |
| 3 | 19 de 23 | as mesmas quatro |

Parece que nada mudou. Mas, lendo as respostas:

- **Maior montanha:** nas duas primeiras rodadas ele disse que era Kingda Ka, que é uma montanha-russa. Na terceira, disse que não sabia. Continua sem ponto, mas não saber é bem melhor do que afirmar um absurdo.
- **Mona Lisa:** respondeu "Leonardo". A correção automática exigia "Vinci" e marcou erro.
- **Telefone:** respondeu Alexander Graham Bell, mas de memória. A prova exigia que a resposta viesse da fonte.

A nota é um resumo. Antes de confiar nela, leia as respostas.

## A correção também erra

Programa que corrige prova procura palavras ou números. Ele pode reprovar uma resposta certa, como a da Mona Lisa, e pode aprovar uma errada em que o número certo aparece no meio do texto. Numa rodada de 40 questões, exigir o número no fim da frase dava 20 certas, e a leitura à mão deu 28.

## Medir o que piorou

Todo conserto pode quebrar outra coisa. Depois de cada mudança, as baterias antigas rodam de novo. Quando possível, a versão anterior roda no mesmo dia, para a comparação ser justa.

Isso mostrou um efeito curioso. A bateria de conversa, que tinha chegado a 73 de 73, deu 70 de 73 no dia seguinte, tanto na versão nova quanto na anterior a ela, com as mesmas três falhas. A última mudança não era a culpada. O mais provável é que alguma alteração entre um dia e outro tenha custado as três respostas, e só a repetição mostrou.

## Repita você mesmo

A versão reduzida traz duas provas inventadas, na pasta [avaliacao](../avaliacao/medir.py). A fechada foi escrita antes de medir e deu, na primeira tentativa, 16 de 20 na escolha do caminho, 12 de 15 nas contas e 12 de 12 na busca. Depois o código foi consertado por causa dela. Pela regra desta página, ela virou prova de ajuste, e escrevemos outra. A segunda deu 15 de 20, 15 de 15 e 12 de 12: as contas subiram, e a escolha do caminho ficou onde estava.

## Regras que ficaram

1. Escreva as perguntas novas antes de medir.
2. Anote a primeira nota. É ela que se divulga.
3. Diga sempre se o número é da primeira tentativa ou de depois do ajuste.
4. Leia as respostas, não só o total.
5. Separe "não sei" de "respondeu errado". São defeitos diferentes.
6. Guarde o que falhou.

Próximo: [Próximos passos](04-proximos-passos.md).
