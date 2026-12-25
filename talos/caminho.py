"""Regras: que tipo de pergunta é esta? Sem modelo, e sempre com a mesma resposta para a mesma frase."""
import datetime
import re

from .texto import numeros

RELOGIO, CONTA, BUSCA, CONVERSA = "relogio", "conta", "busca", "conversa"

HORA = re.compile(r"(?i)\bque horas? (são|é)\b|\bhora certa\b")
DATA = re.compile(r"(?i)\bque dia (da semana )?é hoje\b|\bhoje é que dia\b|\bdata de (hoje|amanhã)\b|\bque dia (da semana )?é amanhã\b|\bem que ano estamos\b")

CONTA_CURTA = re.compile(r"(?i)\b(dobro|triplo|metade|raiz( quadrada)?) de \d")
EXPRESSAO = re.compile(r"\d\s*[-+*/x×÷^]\s*\d")
PEDE_CONTA = re.compile(r"(?i)\b(quanto|calcul\w*|resolv\w*|resultado|qual é (?=[\d(]))")
PEDE_VALOR = re.compile(r"(?i)\b(quant[oa]s?|calcul[ea]r?|qual (é |foi |será )?(o|a) (total|valor|preço|área|perímetro|média|troco|resto|velocidade|distância))\b")
UM_NUMERO_BASTA = re.compile(r"(?i)\braiz\b|\bdobro\b|\btriplo\b|\bmetade\b|\bao quadrado\b|\d\s*%")

PERGUNTA_DE_LIVRO = re.compile(
    r"(?i)^\W*(e )?((em|de|a|com|por) )?(quem|qual|quais|quando|onde|que|quant[oa]s?|o que (é|foi|são|significa)|"
    r"(me )?(explique|explica|fale|fala|conte|conta) (sobre|o que|quem))\b"
)
PERGUNTA_NO_FIM = re.compile(r"(?i)\b(quem|quando|onde|em que (ano|cidade|país|lugar))\W*$")
PESSOAL = re.compile(r"(?i)\b(eu|me|mim|meus?|minhas?|nós|nossos?|nossas?|a gente|você|vocês|seus?|suas?)\b")

DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado", "domingo"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto", "setembro", "outubro",
         "novembro", "dezembro"]


def escolher(pergunta):
    """Devolve RELOGIO, CONTA, BUSCA ou CONVERSA. A ordem importa: a primeira regra que serve ganha."""
    if HORA.search(pergunta) or DATA.search(pergunta):
        return RELOGIO
    # sem pedido de conta, "1914-1918", "25/12/1990" e telefone são período, data e número, não contas
    so_formula = not re.search(r"(?i)[^\W\d_x]", pergunta)
    if CONTA_CURTA.search(pergunta) or EXPRESSAO.search(pergunta) and (so_formula or PEDE_CONTA.search(pergunta)):
        return CONTA
    quantos = len(numeros(pergunta))
    if PEDE_VALOR.search(pergunta) and (quantos >= 2 or quantos and UM_NUMERO_BASTA.search(pergunta)):
        return CONTA
    # "me explique" fala de quem pergunta só na forma; o resto da frase é que diz se o assunto é pessoal
    assunto = re.sub(r"(?i)^\W*me (?=expli|fal|cont)", "", pergunta)
    if (PERGUNTA_DE_LIVRO.search(pergunta) or PERGUNTA_NO_FIM.search(pergunta)) and not PESSOAL.search(assunto):
        return BUSCA
    return CONVERSA


def relogio(pergunta, agora=None):
    """Hora e data saem do relógio do computador, nunca do modelo."""
    agora = agora or datetime.datetime.now()
    if HORA.search(pergunta):
        return f"São {agora:%H:%M}."
    amanha = "amanhã" in pergunta.lower()
    dia = agora + datetime.timedelta(days=1 if amanha else 0)
    return f"{'Amanhã' if amanha else 'Hoje'} é {DIAS[dia.weekday()]}, {dia.day} de {MESES[dia.month - 1]} de {dia.year}."
