# Talos: diário de uma IA local pequena

O Talos é um assistente que roda dentro de um notebook comum: o modelo responde ali mesmo, sem mandar a pergunta para a internet. Este repositório traz duas coisas:

- uma **versão reduzida do código**, que você pode rodar: as regras, a conta feita de dois jeitos, a busca antes da resposta, os testes e a medição;
- o **diário** de como ele foi melhorado: o que se tentou, como se mediu, o que deu certo e o que deu errado.

A versão reduzida foi escrita para este repositório. O serviço completo não está aqui.

## Começo rápido

Você precisa do Python 3.9 ou mais novo e do [Ollama](https://ollama.com), que roda o modelo no seu computador. Para o começo rápido não há mais nada para instalar.

**O que vem de fora:** o Ollama é um programa de terceiros, e o comando `ollama pull` baixa da internet o modelo, também de terceiros, com cerca de 2 GB. O modelo tem licença própria: leia antes de usar em algo comercial. O código deste repositório não baixa nada. Ele só conversa com o Ollama, no endereço do próprio computador. Quem quiser usar a Wikipédia de verdade também traz de fora o pacote `libzim` e o arquivo dela, com cerca de 7 GB. Os dois são opcionais.

```
ollama pull qwen2.5:3b
python -m talos "Quem projetou a Ponte do Arumã?"
```

A resposta:

```
[caminho: busca]
Odila Venturim projetou a Ponte do Arumã.
Fonte: Enciclopédia de exemplo (inventada), verbete "Ponte do Arumã".
```

A ponte e a engenheira não existem. A base de exemplo é toda inventada, de propósito: o modelo não tem como saber a resposta de cor, só lendo o verbete.

Mais duas, para ver os outros caminhos:

```
python -m talos "Comprei 3 cadernos de 14 reais e paguei com uma nota de 50. Quanto recebi de troco?"

[caminho: conta]
8 reais
Conta: 50 - (14 * 3) = 8. O valor saiu em duas montagens.
```

```
python -m talos "Quem foi Bertoldo Vasquim Teranol?"

[caminho: busca]
Não sei: não achei fonte para isso.
```

Sem pergunta, `python -m talos` abre uma tela para perguntar várias. Cada pergunta é independente: esta versão não guarda a conversa.

## Resultado da versão reduzida

Provas de 25/12/2026, com o qwen2.5 de 3 bilhões, em perguntas inventadas e escritas antes de medir. As duas colunas são de primeira tentativa:

| Parte | Primeira prova | Segunda prova, com perguntas novas, depois dos consertos |
|---|---|---|
| Escolha do caminho | 16 de 20 | 15 de 20 |
| Contas | 12 de 15 | 15 de 15 |
| Busca na base inventada | 12 de 12 | 12 de 12 |

- **A escolha do caminho não melhorou.** As quatro frases erradas foram consertadas, e outras cinco, escritas de outro jeito, erraram. Regra escrita à mão acerta a frase que alguém previu. As cinco continuam sem conserto; entre elas, "Já são que horas?" e "Quantos minutos há em 3 horas e meia?".
- **15 de 15 em contas não quer dizer que ela não erra.** Na prova de ajuste, duas de 23 continuam erradas. Numa delas, dividir 186 reais entre 4 amigos e somar 12 de estacionamento virou `(186 + 12) / 4` nas duas montagens. Os valores bateram, e a resposta saiu errada com cara de certa.
- **A busca foi fácil:** são dez verbetes curtos. O 12 de 12 mostra que a peça funciona, não que ela acharia tudo numa enciclopédia inteira.
- **Cada parte foi medida separada.** As contas e a busca foram chamadas direto, sem passar pela escolha do caminho. No uso normal, uma pergunta da segunda prova vai para a conversa e sai sem calculadora e sem aviso: "Em uma sala com 40 alunos, 26 são meninas. Qual a porcentagem de meninas?". Na primeira prova eram três, e elas continuam assim: "O que come o gavião-lanterna?", "Para que servia o motor de Quintela?" e a da geladeira que subiu 5%.
- **A segunda prova também já foi vista.** Quem mudar o código olhando os erros dela precisa escrever outra. As perguntas da primeira estão agora na prova de ajuste.

Para medir no seu computador:

```
python -m unittest                    # 15 testes, sem modelo, em menos de um segundo
python avaliacao/medir.py ajuste      # perguntas usadas nos consertos, com o modelo
python avaliacao/medir.py fechada     # a segunda prova da tabela
```

As respostas inteiras ficam em `avaliacao/saidas/`. Leia antes de confiar na nota.

## O que há em cada pasta

| Pasta ou arquivo | O que faz |
|---|---|
| [talos/caminho.py](talos/caminho.py) | Regras que decidem para onde a pergunta vai |
| [talos/conta.py](talos/conta.py) | O modelo monta a fórmula, o programa calcula e compara |
| [talos/busca.py](talos/busca.py) | Procura o verbete antes de o modelo responder |
| [talos/resposta.py](talos/resposta.py) | Junta as peças e diz de onde veio a resposta |
| [talos/modelo.py](talos/modelo.py) | O único arquivo que fala com o Ollama |
| [talos/texto.py](talos/texto.py) | Lê e escreve números do jeito brasileiro |
| [talos/config.py](talos/config.py) | Endereço, modelo e base, trocáveis por variável de ambiente |
| [dados/](dados/verbetes.json) | Dez verbetes inventados |
| [testes/](testes/test_talos.py) | Testes que não usam o modelo |
| [avaliacao/](avaliacao/medir.py) | As duas provas e o programa que dá a nota |
| [docs/](docs/01-como-funciona.md) | O diário |

Para usar outro modelo ou outro endereço, mude as variáveis `TALOS_MODELO` e `TALOS_OLLAMA`. Se o endereço for de outra máquina, suas perguntas vão para ela. Para usar seus próprios verbetes, aponte `TALOS_VERBETES` para um arquivo no formato da amostra.

### Usar a Wikipédia de verdade

1. Baixe um arquivo `wikipedia_pt_all_nopic` em [download.kiwix.org](https://download.kiwix.org/zim/wikipedia/). É a Wikipédia em português sem imagens; a cópia usada no teste tem 7 GB.
2. Instale o leitor desse formato: `pip install libzim`.
3. Aponte a variável `TALOS_ZIM` para o arquivo. No PowerShell: `$env:TALOS_ZIM = "wikipedia.zim"`. No Linux ou no Mac: `export TALOS_ZIM=wikipedia.zim`.

O leitor é simples: usa só os primeiros parágrafos do verbete, sem a ficha lateral. Foi experimentado com oito perguntas, o que não chega a ser uma prova. Achou o autor de Dom Casmurro e citou o verbete. Já a capital da Austrália ele respondeu de cabeça, com aviso.

O texto da Wikipédia é dos seus autores, sob a licença [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.pt-br). Nenhum trecho dela está neste repositório.

## Por que um modelo tão pequeno

O notebook tem uma placa de vídeo com 4 GB de memória. Um modelo de linguagem precisa caber nela para responder em tempo razoável, e isso limita o tamanho.

O escolhido foi o **qwen2.5 de 3 bilhões de parâmetros**. Ele ocupa 2,4 GB da placa e escreve cerca de 32 pedaços de palavra por segundo. Parâmetros são os números que o modelo ajustou durante o treino; os assistentes conhecidos da nuvem costumam ser muito maiores.

Um modelo desse tamanho escreve bem, mas erra contas, inventa datas e esquece o começo de textos longos. A ideia principal do projeto vem daí:

> Deixar com o modelo só o que ele faz bem, que é entender e escrever. O resto fica com programas comuns e com fontes que dá para conferir.

## O desenho

Este é o serviço completo. A versão reduzida segue o mesmo caminho, sem o estado do notebook e sem as anotações da conversa.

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

## O que o serviço completo faz bem e o que faz mal

| Vai bem | Vai mal |
|---|---|
| Fatos que estão num verbete, com a fonte citada | Fatos sem fonte: ainda inventa datas e afirma coisas falsas |
| Contas do dia a dia, porque quem calcula é o programa | Contas em que a pergunta tem um detalhe fácil de perder, como "dias inteiros" |
| Conversas curtas, lembrando o que foi dito | Textos longos: perde o começo sem avisar |
| Funções curtas em Python | Comandos de terminal: 1 certo em 6 no teste de 23/12 |
| Dizer "não sei" diante de nomes inventados | Conversa aberta com rapidez: leva de 15 a 30 segundos |

## Três números para entender o projeto

Também são do serviço completo, medidos com outras perguntas.

| O que foi medido | Perguntas novas, primeira tentativa | Perguntas já usadas no ajuste |
|---|---|---|
| Contas | 15 de 20 | 64 de 64 |
| Escolha do caminho | 28 de 40 | 60 de 60 |
| Conversa | 48 de 49 | 73 de 73 |

A coluna do meio é a que vale. A da direita mostra como a nota engana quando o teste já foi visto. O motivo está em [Como testamos](docs/03-como-testamos.md).

## Como ler o diário

1. [Como funciona](docs/01-como-funciona.md): o caminho de uma pergunta, com um exemplo que você pode rodar.
2. [Experimentos](docs/02-experimentos.md): o que foi testado, inclusive o que falhou.
3. [Como testamos](docs/03-como-testamos.md): por que quase toda nota alta merece desconfiança.
4. [Próximos passos](docs/04-proximos-passos.md): o que vem e quando desistir de cada ideia.
5. [Glossário](docs/05-glossario.md): os termos em português simples.

Com pressa, leia o experimento 9, das contas. Ele resume o projeto inteiro.

## Limites

- As medições são de um notebook só, feitas entre 23 e 25 de dezembro de 2026.
- As baterias são pequenas, quase todas com menos de 110 perguntas. Servem para achar defeitos, não para comparar o Talos com outros assistentes.
- As baterias do serviço completo não estão publicadas; o diário cita alguns exemplos. As de `avaliacao/` foram inventadas para este repositório, assim como a base. Os exemplos do diário são de conhecimento geral ou foram escritos para ele.
- A nota da versão reduzida não vale para o serviço completo, nem o contrário.
- A linha "Fonte" mostra o verbete que o modelo recebeu. O programa não confere se a resposta está mesmo nele.
- Na versão reduzida, só a busca avisa quando falta fonte. O que as regras mandam para a conversa sai de cabeça e sem aviso, inclusive um fato perguntado com "você", como em "você sabe quem descobriu o Brasil?".
- Este repositório ainda não tem licença de uso definida.
- Este repositório não traz o serviço completo nem a configuração dele.
