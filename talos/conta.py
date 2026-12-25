"""O modelo monta a fórmula; o programa calcula. Só vale o valor que sair de duas montagens diferentes."""
import ast
import json
import math
import operator
import re

from .modelo import gerar
from .texto import mostrar, numeros

OPERACOES = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
FUNCOES = {
    "raiz": math.sqrt,
    "cima": lambda x: math.ceil(x - 1e-9),
    "baixo": lambda x: math.floor(x + 1e-9),
}

INSTRUCAO = """Você monta a conta; quem calcula é a calculadora. Nunca escreva o resultado.
Use só os números da pergunta, os sinais + - * / ** e as funções raiz(x), cima(x) e baixo(x).
Regras:
- aumento de p%: valor * (1 + p/100). desconto de p%: valor * (1 - p/100). p% de um valor: valor * p/100
- parte que se compra ou usa inteira (caixas, viagens): cima(necessário / quanto cabe em cada uma)
- só os grupos completos: baixo(total / tamanho do grupo)
- mais gente termina antes: quantidade1 * tempo1 / quantidade2
- velocidade: distância / tempo. Minutos em horas: minutos / 60
- média: soma dos valores dividida por quantos são
- retângulo: área a * b, perímetro 2 * (a + b)"""

EXEMPLOS = [
    ("Uma mochila de 180 reais está com 25% de desconto. Quanto ela custa agora?", "180 * (1 - 25/100)", "reais"),
    ("Três pedreiros erguem um muro em 8 dias. Quantos dias levam 4 pedreiros?", "3 * 8 / 4", "dias"),
    ("Cabem 6 garrafas em cada caixa. Quantas caixas são precisas para 40 garrafas?", "cima(40 / 6)", "caixas"),
    ("Uma sala tem 5 metros por 4 metros. Qual a área?", "5 * 4", "metros quadrados"),
]
SEPARE = "\n\nAntes de montar, separe: o que se pede e o que cada número quer dizer."

ESQUEMA = {
    "type": "object",
    "properties": {campo: {"type": "string"} for campo in ("pede", "conta", "unidade")},
    "required": ["pede", "conta", "unidade"],
}


def calcular(formula):
    """Calcula sem executar código: só aceita números, as operações acima e as três funções."""
    if len(formula) > 200:
        raise ValueError("fórmula longa demais")

    def valor(no):
        if isinstance(no, ast.Constant) and type(no.value) in (int, float):
            return no.value
        if isinstance(no, ast.UnaryOp) and isinstance(no.op, ast.USub):
            return -valor(no.operand)
        if isinstance(no, ast.BinOp) and isinstance(no.op, ast.Pow):
            base, expoente = valor(no.left), valor(no.right)
            if abs(base) > 1e6 or abs(expoente) > 50:
                raise ValueError("potência grande demais")
            return base ** expoente
        if isinstance(no, ast.BinOp) and type(no.op) in OPERACOES:
            return OPERACOES[type(no.op)](valor(no.left), valor(no.right))
        if isinstance(no, ast.Call) and isinstance(no.func, ast.Name) and no.func.id in FUNCOES and len(no.args) == 1:
            return FUNCOES[no.func.id](valor(no.args[0]))
        raise ValueError("a calculadora não conhece isso")

    resultado = valor(ast.parse(formula.strip(), mode="eval").body)
    if isinstance(resultado, complex) or not math.isfinite(resultado):
        raise ValueError("sem resultado")
    return resultado


def arrumar(formula):
    """Da escrita de gente para a da calculadora: 3,5 x 2 vira 3.5 * 2."""
    formula = formula.split("=")[0].strip()
    for de, para in (("×", "*"), ("÷", "/"), ("−", "-"), ("^", "**"), ("√", "raiz")):
        formula = formula.replace(de, para)
    formula = re.sub(r"(?<=\d)\s*x\s*(?=\d)", " * ", formula)
    formula = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", "", formula)
    formula = re.sub(r"(?<=\d),(?=\d)", ".", formula)
    return re.sub(r"(\d+(?:\.\d+)?)\s*%", r"(\1/100)", formula)


def inventados(formula, pergunta):
    """Números da fórmula que ninguém deu. Vale o da pergunta, a porcentagem convertida e poucas constantes."""
    dados = numeros(pergunta)
    aceitos = {1, 2, 100} | set(dados)
    for n in dados:
        aceitos |= {n / 100, 1 + n / 100, 1 - n / 100}
    if re.search(r"(?i)hora|minuto|segundo|dia|semana|mês|meses|ano", pergunta):
        aceitos |= {7, 12, 24, 30, 52, 60, 365, 3600}
    if re.search(r"(?i)média", pergunta):
        aceitos.add(len(re.findall(r"\d+(?:[.,]\d+)*", pergunta)))  # quantas notas foram dadas
    if re.search(r"(?i)quil|metro|litro|grama|\bk[gm]\b", pergunta):
        aceitos.add(1000)
    usados = [float(n) for n in re.findall(r"\d+(?:\.\d+)?", formula)]
    return [n for n in usados if not any(abs(n - a) < 1e-9 for a in aceitos)]


PRECISOS = re.compile(r"(?i)\bquant[oa]s (\w+ ){0,4}?(preciso|precisa|precisam|precisamos|compro|são (precis|necessári)[oa]s)\b")
SE_DIVIDE = re.compile(r"(?i)\bquant[oa]s (reais|litros?|(quilô)?metros?|quilos?|gramas?|horas?|minutos?|dias|meses|anos)\b")


def inteira(formula, pergunta):
    """Quem precisa de 3,4 ônibus precisa de 4. O modelo às vezes esquece disso, ou arredonda para baixo."""
    if not PRECISOS.search(pergunta) or SE_DIVIDE.search(pergunta) or "cima(" in formula:
        return formula
    return formula.replace("baixo(", "cima(") if "baixo(" in formula else f"cima({formula})"


def montar(pergunta, exemplos, fim, sorte, gera):
    """Uma montagem: (fórmula, valor, unidade), ou None se nem a segunda tentativa serviu."""
    mensagens = [{"role": "system", "content": INSTRUCAO}]
    for frase, formula, unidade in exemplos:
        ficha = {"pede": unidade, "conta": formula, "unidade": unidade}
        mensagens += [{"role": "user", "content": frase},
                      {"role": "assistant", "content": json.dumps(ficha, ensure_ascii=False)}]
    mensagens.append({"role": "user", "content": pergunta + fim})
    for _ in range(2):
        bruto = gera(mensagens, ESQUEMA, sorte)
        try:
            ficha = json.loads(bruto)
            formula = inteira(arrumar(ficha["conta"]), pergunta)
            if sobra := inventados(formula, pergunta):
                raise ValueError("a pergunta não traz " + ", ".join(mostrar(n) for n in sobra))
            return formula, calcular(formula), ficha["unidade"].strip()[:30]
        except (ValueError, KeyError, SyntaxError, TypeError, ArithmeticError, RecursionError) as erro:
            mensagens += [{"role": "assistant", "content": bruto},
                          {"role": "user", "content": f"Essa conta não serve: {erro}. Monte de novo."}]
    return None


def resolver(pergunta, gera=gerar):
    """Devolve (texto, valor). O valor é None quando a conta não fechou."""
    direta = re.fullmatch(r"(?i)[^\w(+-]*(?:quanto (?:é|dá)|calcule)?\s*([\d\s.,+*/x×÷^()-]+?)\s*[?.=]*", pergunta)
    if direta:  # "quanto é 17 x 23?" já é a fórmula: não precisa de modelo
        try:
            formula = arrumar(direta[1])
            valor = calcular(formula)
            return f"{mostrar(valor)}\nConta: {formula} = {mostrar(valor)}, feita direto pelo programa.", valor
        except (ValueError, SyntaxError, ArithmeticError):
            pass

    ao_contrario = EXEMPLOS[::-1]
    jeitos = [(EXEMPLOS, "", 0), (EXEMPLOS, SEPARE, 0),                            # os dois jeitos
              (ao_contrario, "", 0), (EXEMPLOS, "", 1), (EXEMPLOS, SEPARE, 2)]     # até três desempates
    vistos = []
    for n, (exemplos, fim, sorte) in enumerate(jeitos):
        if n == 2 and not vistos:
            break  # nenhum dos dois jeitos deu conta que preste; insistir só gasta tempo
        nova = montar(pergunta, exemplos, fim, sorte, gera)
        if not nova:
            continue
        for formula, valor, unidade in vistos:
            if math.isclose(valor, nova[1], rel_tol=1e-6, abs_tol=1e-9):
                escrito = mostrar(valor)
                return f"{escrito} {unidade}".strip() + f"\nConta: {formula} = {escrito}. O valor saiu em duas montagens.", valor
        vistos.append(nova)
    if not vistos:
        return "Não consegui montar essa conta.", None
    return "A conta não fechou: cada montagem deu um valor (" + "; ".join(mostrar(v[1]) for v in vistos) + ").", None
