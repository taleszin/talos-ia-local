"""Junta as peças: escolhe o caminho, chama quem sabe responder e conta de onde veio a resposta."""
import re
from dataclasses import dataclass
from typing import Optional

from . import busca, caminho, conta
from .modelo import gerar

NAO_SEI = "Não sei: não achei fonte para isso."
AVISO = "Sem fonte: respondi de cabeça, confira antes de usar."


@dataclass
class Resposta:
    texto: str
    caminho: str
    fonte: str = ""
    valor: Optional[float] = None


def nao_soube(texto):
    return not texto or bool(re.search(r"(?i)\bn[ãa]o sei\b", texto))


def pela_fonte(pergunta):
    """Lê o verbete e responde. Sem verbete, responde de cabeça com aviso, ou admite que não sabe."""
    verbete = busca.procurar(pergunta)
    if verbete:
        texto = gerar([{"role": "user", "content":
                        f"Verbete {verbete['titulo']}:\n{verbete['texto']}\n\n"
                        f"Usando só o texto acima, responda em português, em uma ou duas frases: {pergunta}\n"
                        "Se o texto não responder, escreva apenas NAO SEI."}])
        if not nao_soube(texto):
            fonte = f"{verbete['obra']}, verbete \"{verbete['titulo']}\""
            return Resposta(f"{texto}\nFonte: {fonte}.", caminho.BUSCA, fonte)
    texto = gerar([{"role": "system", "content":
                    "Responda em uma frase, em português. Se não tiver certeza, ou se não conhecer o nome citado, "
                    "escreva apenas NAO SEI."},
                   {"role": "user", "content": pergunta}])
    return Resposta(NAO_SEI if nao_soube(texto) else f"{texto}\n{AVISO}", caminho.BUSCA)


def responder(pergunta):
    rota = caminho.escolher(pergunta)
    if rota == caminho.RELOGIO:
        return Resposta(caminho.relogio(pergunta), rota, "relógio do computador")
    if rota == caminho.CONTA:
        texto, valor = conta.resolver(pergunta)
        return Resposta(texto, rota, "calculadora" if valor is not None else "", valor)
    if rota == caminho.BUSCA:
        return pela_fonte(pergunta)
    return Resposta(gerar([{"role": "system", "content": "Converse em português do Brasil, em poucas frases."},
                           {"role": "user", "content": pergunta}]), rota)
