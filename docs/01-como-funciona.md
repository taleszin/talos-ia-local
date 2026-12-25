# Como funciona

Esta página descreve o serviço completo. A versão reduzida deste repositório não lê arquivos que a pessoa envie nem guarda a conversa, e a base que vem com ela é inventada, não a Wikipédia.

Um modelo de linguagem faz uma coisa: dado um texto, escreve uma continuação provável. Ele não consulta nada, não calcula e não sabe quando está errado. Num modelo grande isso aparece pouco. Num pequeno, aparece o tempo todo.

Por isso, no Talos, o modelo é só uma das quatro peças.

| Peça | O que faz | Exemplo |
|---|---|---|
| Regras | Reconhecem o tipo da pergunta | "que dia é hoje?" não precisa de modelo |
| Programa | Calcula, conta, lê arquivo, vê a hora | soma uma coluna de planilha |
| Fonte | Guarda texto conferível | a Wikipédia em português, sem imagens, no disco |
| Modelo | Entende a pergunta e escreve a resposta | resume o trecho que o programa achou |

## O caminho de uma pergunta

### 1. As regras decidem para onde ela vai

Regras são instruções fixas, escritas por gente. "Que horas são?" vai para o relógio. "Quanto é 15% de 80?" vai para o caminho das contas. "Quem escreveu Hamlet?" vai para a busca.

A vantagem é a previsibilidade: a mesma frase segue sempre o mesmo caminho. A desvantagem é que as pessoas perguntam de mil jeitos, e uma frase torta pode cair no lugar errado. Boa parte dos erros medidos foi desse tipo, e não do modelo.

### 2. O programa faz o que precisa ser exato

Hora, data, contagem, soma de planilha e busca em texto têm resposta exata. Nessas tarefas o programa responde sozinho ou entrega o dado pronto ao modelo.

### 3. A fonte vem antes da memória

Em pergunta sobre o mundo, o programa procura primeiro na cópia local da Wikipédia. Se acha, entrega o trecho ao modelo, que responde a partir dele e cita o verbete.

Se não acha, há duas saídas: responder de cabeça, com um aviso visível de que não há fonte, ou dizer que não sabe. O aviso não deixa a resposta certa. Ele só conta a quem lê que aquilo precisa ser conferido.

### 4. O modelo escreve

Só aqui entra o modelo, e já com o material na mão. Ler um trecho e responder é bem mais fácil para ele do que lembrar sozinho.

## Por que o programa calcula e o modelo só monta a fórmula

O modelo não faz contas: escreve o número que parece combinar com a frase. Às vezes acerta, porque viu contas parecidas no treino. Um programa de calculadora não tem esse problema, mas não entende português.

A solução é dividir o trabalho. Imagine a pergunta:

> Um pacote tem 12 biscoitos. Comprei 5 pacotes e já comi 8. Quantos sobraram?

1. O modelo lê e escreve a fórmula: `12 * 5 - 8`.
2. O modelo lê de novo e monta por outro jeito: `5 * 12 - 8`.
3. O programa calcula as duas. Deram 52 e 52, então o valor vale.
4. Se os valores fossem diferentes, haveria até três novas tentativas de desempate.
5. Sem acordo, a resposta é que a conta não fechou.

Este exemplo mínimo, escrito para esta página, mostra a ideia. As fórmulas estão digitadas à mão, no lugar do modelo:

```python
import ast
import operator

OPERACOES = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
}


def calcular(formula):
    """Aceita só números e as quatro operações."""
    def valor(no):
        if isinstance(no, ast.Constant) and type(no.value) in (int, float):
            return no.value
        if isinstance(no, ast.BinOp) and type(no.op) in OPERACOES:
            return OPERACOES[type(no.op)](valor(no.left), valor(no.right))
        raise ValueError("fórmula não aceita")
    return valor(ast.parse(formula, mode="eval").body)


def conferir(formulas):
    """Devolve o primeiro valor que aparecer duas vezes."""
    vistos = []
    for formula in formulas:
        resultado = round(calcular(formula), 6)
        if resultado in vistos:
            return resultado
        vistos.append(resultado)
    return None


print(conferir(["12 * 5 - 8", "5 * 12 - 8"]))              # 52
print(conferir(["12 * 5 + 8", "5 * 12 - 8", "60 - 8"]))    # 52, no desempate
print(conferir(["12 * 5 + 8", "5 * 12 - 8"]))              # None: não fechou
```

A versão que usa o modelo de verdade está em [talos/conta.py](../talos/conta.py). Além de comparar, ela recusa fórmula com número que a pergunta não trouxe, fora algumas constantes, como 100, 60 e 1000.

### O que isso não resolve

Comparar dois jeitos pega o descuido, mas não o mal-entendido. Se o modelo ler a pergunta errado nas duas vezes, os valores vão bater e a resposta sairá errada com cara de certa. Isso aconteceu, e está no [experimento 9](02-experimentos.md#9-e-se-o-programa-fizer-a-conta).

## O que ele não faz

O Talos consulta e responde. Ele não muda nada no notebook nem publica nada. Trabalho maior fica com o dono ou com um assistente na nuvem.

Próximo: [Experimentos](02-experimentos.md).
