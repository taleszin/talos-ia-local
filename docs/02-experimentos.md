# Experimentos

Cada experimento segue a mesma ficha: pergunta, hipótese, medida, resultado, limite e o que mudou. Os que falharam estão aqui também.

**Como ler os números.** "Primeira tentativa" quer dizer que as perguntas eram novas para o Talos. "Depois do ajuste" quer dizer que alguém viu os erros e consertou antes de medir de novo. A segunda nota é sempre mais bonita e vale menos. O motivo está em [Como testamos](03-como-testamos.md).

As hipóteses foram resumidas para este diário a partir do que cada teste procurava responder.

| # | Pergunta | Em uma linha |
|---|---|---|
| 1 | [Qual modelo cabe?](#1-qual-modelo-cabe-em-4-gb) | Dois reprovados; o titular mudou depois |
| 2 | [Instrução escrita ajuda?](#2-dar-instruções-escritas-ajuda) | Em algumas tarefas; em outras, atrapalha |
| 3 | [Regra ou modelo?](#3-regra-ou-modelo-para-ler-registros) | Regra resolveu 69 de 74 |
| 4 | [Aguenta trabalho seguido?](#4-ele-aguenta-trabalho-seguido) | Sim, no teste de 30 minutos |
| 5 | [Quanto texto ele lembra?](#5-quanto-texto-ele-lembra) | Até umas 2.000 palavras |
| 6 | [Como vai no geral?](#6-um-retrato-geral-sem-maquiagem) | Conversa ruim: 1 diálogo inteiro em 16 |
| 7 | [Dá para conversar?](#7-dá-para-conversar-com-ele) | Melhorou muito, e a nota se manteve em frases novas |
| 8 | [Ele escolhe o caminho certo?](#8-ele-escolhe-o-caminho-certo) | 60 de 60 no ajuste, 28 de 40 em frases novas |
| 9 | [E se o programa fizer a conta?](#9-e-se-o-programa-fizer-a-conta) | 15 de 20 na primeira tentativa |
| 10 | [Avisar quando não há fonte?](#10-avisar-quando-não-há-fonte) | O aviso funciona, mas não corrige o fato |
| 11 | [Dá para inventar menos?](#11-dá-para-inventar-menos) | Sem piora; o ganho não foi medido em número |
| 12 | [Contexto](#12-contexto-em-teste) | Em teste |

---

## 1. Qual modelo cabe em 4 GB?

**Pergunta.** Entre quatro modelos pequenos, qual escolhe bem as ferramentas e responde rápido?

**Hipótese.** O maior que couber na placa será o melhor.

**Como foi medido.** Oito frases em que o modelo tinha de escolher a ferramenta certa, mais a velocidade na placa de vídeo. Primeira tentativa.

| Modelo | Pedaços por segundo | Memória da placa | Ferramenta certa | Tempo para decidir |
|---|---|---|---|---|
| qwen3 1.7b | 41 | 1,7 GB | 8 de 8 | 1,1 s |
| qwen2.5 3b | 32 | 2,4 GB | 8 de 8 | 1,0 s |
| llama3.2 3b | 35 | 2,7 GB | 5 de 8 | 1,2 s |
| qwen3 4b | 21 | 3,1 GB | 2 de 8 com limite curto de texto; 5 de 5 com folga | 16 a 33 s |

**Resultado.** A hipótese caiu. O maior, qwen3 4b, acertava quando tinha espaço para pensar, mas levava até 33 segundos para decidir. **Reprovado.** O llama3.2 3b era rápido e errou 3 de 8. **Reprovado.**

Sobraram dois. Em 20 frases novas, o de 1.7b acertou 16 em 4,7 segundos e o de 3b acertou 18 em 6,6 segundos. O menor ficou como titular, pela velocidade.

**A decisão mudou no mesmo dia.** Uma bateria maior, a do experimento 2, mostrou o de 3b bem à frente em escolher ferramenta e em entender pedido vago, e ele virou o titular. O menor ainda ganhou em separar pedidos por tipo: 26 de 28, contra 21 de 28.

**Limite.** Oito frases servem para descartar, não para garantir.

**O que mudou.** Titular: qwen2.5 3b. Também se viu que os dois melhores inventavam nomes de peças mesmo com os dados certos na frente. Desde então, números e nomes saem do programa, não do modelo.

## 2. Dar instruções escritas ajuda?

**Pergunta.** Um guia curto por tarefa, entregue junto com a pergunta, melhora o modelo pequeno?

**Hipótese.** Mais orientação, mais acertos.

**Como foi medido.** Três versões: A sem apoio, B com guia, C com guia e rotinas prontas. Cada frase rodou três vezes. O número é a porcentagem de acertos. Os guias foram escritos durante o trabalho, então não trate estas notas como prova fechada.

| Tarefa | 1.7b A | 1.7b B | 1.7b C | 3b A | 3b B | 3b C |
|---|---|---|---|---|---|---|
| Escolher ferramenta (21 frases) | 81 | 81 | 71 | 100 | 90 | 90 |
| Entender pedido vago (6) | 17 | 33 | 61 | 50 | 83 | 83 |
| Extrair campos de um texto (36) | 67 | 64 | 75 | 72 | 74 | 86 |

**Resultado.** Hipótese certa pela metade. O guia ajudou muito no pedido vago e **atrapalhou** a escolha de ferramenta, que no modelo de 3b caiu de 100 para 90. Num modelo pequeno, texto a mais também distrai.

**Limite.** As três repetições saíram quase idênticas; a amostra real é o número de frases. Com 6 pedidos vagos, cada frase pesa muito. Outras duas tarefas da bateria tratavam de segurança e ficaram fora desta publicação.

**O que mudou.** Guia só onde o teste mostrou ganho. A escolha de ferramenta ficou sem guia.

## 3. Regra ou modelo para ler registros?

**Pergunta.** Diante de 74 tarefas automáticas que falharam, o modelo consegue dizer a causa de cada uma?

**Hipótese.** Ler o registro de erro e dizer a causa é trabalho para o modelo.

**Como foi medido.** Primeiro, só o modelo nas 30 mais recentes. Depois, regras fixas primeiro e o modelo no que sobrasse.

**Resultado.** Sozinho, o modelo acertou cerca de 8 de 30: ele se prendia ao texto sem importância. Com regras, 69 das 74 foram resolvidas sem modelo. As outras 5 foram para ele: 3 boas, 1 errada e 1 duvidosa.

**Limite.** Só 2 das respostas por regra foram conferidas, por amostra. As regras foram escritas olhando para esses registros. Construir e conferir deu mais trabalho do que ler tudo uma vez; só compensa se a tarefa se repetir.

**O que mudou.** A ordem do projeto inteiro: regra primeiro, modelo por último.

## 4. Ele aguenta trabalho seguido?

**Pergunta.** O notebook esquenta, fica lento ou falha depois de muito uso?

**Hipótese.** A placa esquenta e a velocidade cai.

**Como foi medido.** Trinta minutos de tarefas, em quatro trechos.

**Resultado.** 267 tarefas, 12 falhas, placa a no máximo 79 °C e nenhuma perda de velocidade. As 12 falhas eram a mesma frase, repetida.

**Limite.** A memória livre chegou a 0,4 GB. O aperto deste notebook é a memória, não o calor.

**O que mudou.** Uma lição para aquela frase zerou as falhas dela. Com pouca memória, o Talos passou a usar o modelo menor.

## 5. Quanto texto ele lembra?

**Pergunta.** A partir de que tamanho ele esquece?

**Hipótese.** A memória vai piorando aos poucos.

**Como foi medido.** Um dado escondido no começo, no meio ou no fim de um texto, e depois a pergunta sobre ele. Foram 54 perguntas com texto e 36 com conversa. A janela era de 4.096 pedaços. Primeira tentativa.

| Tamanho do texto | Começo e meio | Fim |
|---|---|---|
| Até 2.000 palavras | 18 de 18 | 9 de 9 |
| 2.500 palavras ou mais | 0 de 18 | 9 de 9 |

**Resultado.** A hipótese caiu. Não piora aos poucos: é um degrau. Quando o texto não cabe, o começo é cortado antes de o modelo ler. Em conversas com falas longas ocorreu o mesmo: até 10 trocas, tudo certo; com 15 e 20, perdeu o começo nas 6 tentativas.

**O pior.** O corte é silencioso. Em vez de dizer que não viu o dado, ele às vezes inventa um.

**Limite.** Os textos eram montados para o teste, com um único dado a achar.

**O que mudou.** Passou a existir uma anotação à parte com o que a pessoa contou, que não se perde quando a conversa cresce. O tema continua no experimento 12.

## 6. Um retrato geral, sem maquiagem

**Pergunta.** Como vai o Talos em quatro usos comuns, antes de novos consertos?

**Hipótese.** Nenhuma. Era para achar defeito.

**Como foi medido.** Uma rodada de cada bateria, com o programa parado, sem consertos no meio. Notas conferidas à mão.

| Bateria | Certas |
|---|---|
| Programação | 12 de 20 |
| Memória de texto e conversa | 66 de 90 |
| Pesquisa | 55 de 65 |
| Conversa, por fala | 37 de 66 |
| Conversa, diálogo inteiro sem erro | 1 de 16 |

**Resultado por dentro.**

- **Programação:** Python foi bem, 8 de 10, e SQL também, 3 de 4. Comandos de terminal foram mal, 1 de 6.
- **Pesquisa:** as 8 perguntas sobre coisas inventadas foram todas recusadas, como deviam. Já "quanto é 17 vezes 23?" recebeu um "não sei".
- **Conversa:** "onde ele nasceu?", dito logo depois de falar de um escritor, não funcionava. Outras continuações traziam o estado do notebook, sem nada a ver.

**Limite.** Uma rodada só.

**O que mudou.** Ficou claro que boa parte das falhas era do programa em volta, não do modelo. Trocar de modelo não resolveria. O trabalho seguinte foi nas conversas.

## 7. Dá para conversar com ele?

**Pergunta.** Ele entende "ele", "a segunda", "e por quê?" e lembra o que foi dito?

**Hipótese.** Tratar conversa como caminho próprio, com anotações do que já foi dito, resolve mais do que mudar a instrução do modelo.

**Como foi medido.** Primeiro, perguntas em sequência sobre pessoas e fatos. Depois, 10 conversas com 73 falas. Por fim, um conjunto novo de 49 falas.

| Conjunto | Antes | Depois do ajuste | Conjunto novo, primeira tentativa |
|---|---|---|---|
| Perguntas em sequência | 26 de 32 | 31 de 32 | 31 de 34 |
| Falas em conversa | 57 de 73 | 73 de 73 | 48 de 49 |
| Conversas inteiras sem erro | 2 de 10 | 10 de 10 | não anotado |

**Resultado.** Foi o maior avanço do projeto, e a nota se manteve em falas novas. No conjunto novo de perguntas em sequência, a rodada seguinte deu 33 de 34, já como prova vista. Na conversa houve ainda uma leva intermediária de 66 falas novas, com 62 certas na primeira rodada gravada; os erros dela também foram usados no ajuste.

**Limite.** No dia seguinte, a bateria de 73 falas deu 70, provavelmente por efeito de outras mudanças. O tom ainda sai genérico às vezes. Perguntas curtas demais, como "de que matéria?", podem voltar como pergunta. A primeira medida, a de "antes", foi feita com o notebook ocupado; por isso os tempos não são comparados aqui.

**O que mudou.** Conversa virou um caminho separado do de fatos. Nascimento, morte e obras passaram a sair da ficha do verbete, lida por programa.

## 8. Ele escolhe o caminho certo?

**Pergunta.** A pergunta falada, fora de ordem, chega à peça certa?

**Hipótese.** Reescrever a frase falada numa ordem mais simples, antes das regras, corrige a maioria dos desvios.

**Como foi medido.** 60 frases com o caminho certo anotado, usadas no ajuste. Depois, 40 frases novas. Por fim, outras 24 novas.

| Conjunto | Primeira medida | Depois do ajuste |
|---|---|---|
| 60 frases de ajuste | 48 de 60 | 60 de 60 |
| 40 frases novas | **28 de 40** | 34 e depois 38 de 40 |
| 24 frases novas | **23 de 24** | 24 de 24 |

**Resultado.** Este é o melhor aviso do diário. Com as 60 frases praticamente resolvidas, a primeira leva nova deu só 28 de 40. O ajuste tinha decorado frases, não aprendido o jeito de perguntar. Depois de mais consertos, a segunda leva nova foi bem: 23 de 24.

**Limite.** 24 frases são poucas para dizer que está resolvido.

**O que mudou.** Data e hora passaram a vir do relógio. Pergunta sobre o mundo passou a procurar fonte antes de sair de cabeça. "Quem" e "quando" sem texto que sustente viram "não sei".

## 9. E se o programa fizer a conta?

**Pergunta.** Dá para confiar numa conta feita por um modelo pequeno?

**Hipótese.** O modelo entende o problema, mas calcula mal. Se ele só montar a fórmula, os erros caem.

**Passo 1: medir o problema.** 40 questões de matemática e física, uma vez cada, lidas à mão: 28 certas. A surpresa foi a causa. Dos 12 erros, 9 vinham de sair do caminho, ao abrir uma ferramenta sem relação ou passar a pergunta adiante sem precisar. Só 3 eram de conta ou leitura.

**Passo 2: mandar resolver direto.** Uma regra simples, sem calculadora, levou de 33 para 42 certas em 54 questões. O tempo mediano nas 24 novas caiu de 32 para 22 segundos. Mas três contas pioraram, e os erros que restaram ficaram mais perigosos: vinham ditos com segurança.

**Passo 3: fórmula do modelo, cálculo do programa.** Em 106 questões, parte delas já vista:

| Jeito | Resultado |
|---|---|
| Montar a fórmula uma vez | 97 certas, 8 erradas sem aviso, 1 sem conta |
| Aceitar só quando dois jeitos dão o mesmo valor | 89 aceitas, nenhuma errada |

**Passo 4: a prova honesta.** 20 perguntas novas, do dia a dia: **15 de 20 na primeira tentativa**. A calculadora foi usada em 15 delas, com 13 certas. Nas outras duas, os dois jeitos concordaram no valor errado: num caso o modelo esqueceu os juros, no outro não arredondou para dias inteiros. O "nenhuma errada" do passo 3 não se repetiu.

Depois dos ajustes, as mesmas 20 deram 20 de 20, e 64 questões já vistas deram 64 de 64. Esses números mostram que os consertos pegaram, não que ele acerta tudo.

**Limite.** Cada conta leva uns 10 segundos. Não houve nova prova fechada depois dos ajustes.

**O que mudou.** O caminho da fórmula entrou em uso. A resposta mostra como a conta foi montada, para a pessoa conferir. Sem acordo entre os jeitos, ele diz que a conta não fechou.

## 10. Avisar quando não há fonte?

**Pergunta.** Dá para mostrar quando a resposta saiu só da memória do modelo?

**Hipótese.** O programa sabe se houve fonte; basta escrever isso na resposta.

**Como foi medido.** 40 perguntas para as quais não se esperava fonte certa, 10 falas de conversa e 10 perguntas com fonte. Medido depois dos ajustes.

| Grupo | O que saiu |
|---|---|
| 40 sem fonte certa | 30 com o aviso "de cabeça", 7 com fonte, 3 "não sei" |
| 10 de conversa | nenhuma com aviso, como devia |
| 10 com fonte | todas iguais a antes |

**Resultado.** O aviso aparece onde deve e não atrapalha o resto.

**Limite.** O teste conferiu o aviso, não se a resposta era verdadeira. O modelo ainda inventa: uma das respostas dizia que tubarão não tem dentes. O aviso diz "confira", não "está certo".

**O que mudou.** Entrou em uso junto com as contas.

## 11. Dá para inventar menos?

**Pergunta.** Se uma continuação como "e em que ano ele morreu?" vier depois de uma resposta sem fonte, ele pode procurar em vez de inventar?

**Hipótese.** Ler o verbete também nas continuações reduz a invenção.

**Como foi medido.** As baterias de conversa rodaram na versão nova e na anterior, no mesmo dia. Mais 10 perguntas foram feitas no serviço em uso.

**Resultado.** Sem piora: 70 de 73 e 65 de 66 nas duas versões, com as mesmas falhas. O último conjunto parou no limite de 2 horas, com 43 de 43 certas até ali. É, portanto, uma medida incompleta.

**Limite.** Este teste mostra que nada quebrou. **Não** mede quanto a invenção diminuiu. Falta uma bateria feita para isso.

**O que mudou.** Continuação sem fonte agora lê o verbete, e quantidades saem com a frase que as sustenta.

## 12. Contexto (em teste)

**Pergunta.** Como manter o assunto numa conversa longa sem misturar o que já passou, e como recomeçar do zero quando a pessoa quiser?

**Situação.** Em teste. Não há resultado para publicar. Esta ficha será preenchida com a primeira nota em perguntas novas, boa ou ruim.

---

## O que ficou de pé

1. Boa parte dos erros estava em volta do modelo, não nele.
2. Instrução a mais pode piorar um modelo pequeno.
3. O que precisa ser exato fica com o programa.
4. Duas respostas iguais não são prova de resposta certa.
5. Nota alta em pergunta já vista não diz quase nada.

Próximo: [Como testamos](03-como-testamos.md).
