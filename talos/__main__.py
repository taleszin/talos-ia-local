"""python -m talos "sua pergunta", ou só python -m talos para perguntar várias."""
import sys

from .modelo import SemModelo
from .resposta import responder


def mostrar(pergunta):
    r = responder(pergunta)
    print(f"[caminho: {r.caminho}]\n{r.texto}\n")


def principal():
    for saida in (sys.stdout, sys.stderr):
        saida.reconfigure(encoding="utf-8")
    try:
        if len(sys.argv) > 1:
            mostrar(" ".join(sys.argv[1:]))
            return 0
        print("Escreva a pergunta e tecle Enter. Linha vazia encerra. Cada pergunta é independente.")
        while pergunta := input("> ").strip():
            mostrar(pergunta)
    except SemModelo as erro:
        print(erro, file=sys.stderr)
        return 1
    except (EOFError, KeyboardInterrupt):
        pass
    return 0


sys.exit(principal())
