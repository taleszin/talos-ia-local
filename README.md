# Talos: diário de uma IA local pequena

O Talos é um assistente que roda inteiro dentro de um notebook comum, sem mandar a pergunta para a internet. Este repositório conta como ele foi melhorado: o que se tentou, como se mediu, o que deu certo e o que deu errado.

Aqui há **só documentação**. Não há código do serviço nem instalador.

## Por que um modelo tão pequeno

O notebook tem uma placa de vídeo com 4 GB de memória. Um modelo de linguagem precisa caber nela para responder em tempo razoável, e isso limita o tamanho.

O escolhido foi o **qwen2.5 de 3 bilhões de parâmetros**. Ele ocupa 2,4 GB da placa e escreve cerca de 32 pedaços de palavra por segundo. Parâmetros são os números que o modelo ajustou durante o treino; os assistentes conhecidos da nuvem costumam ser muito maiores.

Um modelo desse tamanho escreve bem, mas erra contas, inventa datas e esquece o começo de textos longos. A ideia principal do projeto vem daí:

> Deixar com o modelo só o que ele faz bem, que é entender e escrever. O resto fica com programas comuns e com fontes que dá para conferir.

## O desenho

```mermaid
flowchart TD
    P["Pergunta"] --> R{"Regras: que tipo de pergunta é?"}
    R -->|"hora, data, estado do notebook"| G["Programa responde"]
    R -->|"conta"| F["Modelo monta a fórmula de dois jeitos"]
    F --> C["Programa calcula e compara"]
    R -->|"fato do mundo"| W["Programa procura na Wikipédia guardada no disco"]
    W -->|"achou"| L["Modelo responde lendo o trecho"]
    W -->|"não achou"| M["Modelo responde de cabeça, com aviso, ou diz que não sabe"]
    R -->|"conversa"| D["Modelo conversa, com anotações do que já foi dito"]
    G --> S["Resposta"]
    C --> S
    L --> S
    M --> S
    D --> S
```

O caminho está explicado passo a passo em [Como funciona](docs/01-como-funciona.md).

## O que ele faz bem e o que faz mal

| Vai bem | Vai mal |
|---|---|
| Fatos que estão num verbete, com a fonte citada | Fatos sem fonte: ainda inventa datas e afirma coisas falsas |
| Contas do dia a dia, porque quem calcula é o programa | Contas em que a pergunta tem um detalhe fácil de perder, como "dias inteiros" |
| Conversas curtas, lembrando o que foi dito | Textos longos: perde o começo sem avisar |
| Funções curtas em Python | Comandos de terminal: 1 certo em 6 no teste de 23/12 |
| Dizer "não sei" diante de nomes inventados | Conversa aberta com rapidez: leva de 15 a 30 segundos |

## Três números para entender o projeto

| O que foi medido | Perguntas novas, primeira tentativa | Perguntas já usadas no ajuste |
|---|---|---|
| Contas | 15 de 20 | 64 de 64 |
| Escolha do caminho | 28 de 40 | 60 de 60 |
| Conversa | 48 de 49 | 73 de 73 |

A coluna do meio é a que vale. A da direita mostra como a nota engana quando o teste já foi visto. O motivo está em [Como testamos](docs/03-como-testamos.md).

## Como ler

1. [Como funciona](docs/01-como-funciona.md): o caminho de uma pergunta, com um exemplo que você pode rodar.
2. [Experimentos](docs/02-experimentos.md): o que foi testado, inclusive o que falhou.
3. [Como testamos](docs/03-como-testamos.md): por que quase toda nota alta merece desconfiança.
4. [Próximos passos](docs/04-proximos-passos.md): o que vem e quando desistir de cada ideia.
5. [Glossário](docs/05-glossario.md): os termos em português simples.

Com pressa, leia o experimento 9, das contas. Ele resume o projeto inteiro.

## Limites deste diário

- As medições são de um notebook só, feitas entre 23 e 25 de dezembro de 2026.
- As baterias são pequenas, quase todas com menos de 110 perguntas. Servem para achar defeitos, não para comparar o Talos com outros assistentes.
- As perguntas de teste não estão publicadas. Os exemplos do texto são de conhecimento geral ou foram escritos para esta página.
- Detalhes de segurança do serviço ficaram de fora de propósito.
