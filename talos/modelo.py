"""Conversa com o Ollama. É o único arquivo que fala com o modelo."""
import json
import urllib.error
import urllib.request

from . import config

# Sem proxy: com um configurado no sistema, a pergunta sairia do computador antes de chegar ao Ollama.
abrir = urllib.request.build_opener(urllib.request.ProxyHandler({})).open


class SemModelo(RuntimeError):
    """O Ollama não respondeu, ou o modelo não está instalado."""


def gerar(mensagens, esquema=None, sorte=0, limite=300):
    """Devolve o texto do modelo.

    esquema: formato JSON que a resposta tem de seguir.
    sorte: 0 pede a resposta mais provável; outro número permite variação.
    """
    pedido = {
        "model": config.MODELO,
        "messages": mensagens,
        "stream": False,
        "options": {
            "temperature": 0.7 if sorte else 0,
            "seed": sorte,
            "num_ctx": 4096,
            "num_predict": limite,
        },
    }
    if esquema:
        pedido["format"] = esquema
    http = urllib.request.Request(
        config.OLLAMA + "/api/chat",
        data=json.dumps(pedido).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with abrir(http, timeout=300) as resposta:
            return json.load(resposta)["message"]["content"].strip()
    except urllib.error.HTTPError as erro:
        raise SemModelo(f"O Ollama recusou o pedido ({erro.code}). Já rodou: ollama pull {config.MODELO}?") from erro
    except OSError as erro:
        raise SemModelo(f"Não achei o Ollama em {config.OLLAMA}. Ele está aberto?") from erro
