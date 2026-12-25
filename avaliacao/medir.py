"""Roda uma prova e mostra a nota.

    python avaliacao/medir.py ajuste
    python avaliacao/medir.py fechada

As respostas inteiras ficam em avaliacao/saidas/, para ler antes de confiar na nota.
"""
import json
import re
import sys
import time
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))

from talos import caminho, config, conta, resposta  # noqa: E402
from talos.modelo import SemModelo  # noqa: E402
from talos.texto import sem_acento  # noqa: E402

CERTA, NAO_RESPONDEU, ERRADA = "certa", "não respondeu", "errada"


def corrigir_caminho(pergunta, esperado):
    veio = caminho.escolher(pergunta)
    return veio, CERTA if veio == esperado else ERRADA


def corrigir_conta(pergunta, esperado):
    texto, valor = conta.resolver(pergunta)
    if valor is None:
        return texto, NAO_RESPONDEU
    return texto, CERTA if abs(valor - esperado) < 0.01 else ERRADA


def igualar(texto):
    """Sem acento e sem ponto de milhar, para 1904 e 1.904 valerem o mesmo."""
    return re.sub(r"(?<=\d)\.(?=\d{3})", "", sem_acento(texto))


def contem(escrita, esperado):
    """A resposta esperada, começando numa palavra. Número tem de vir inteiro: 14 não vale dentro de 1914."""
    alvo = igualar(esperado)
    return bool(re.search(r"(?<![\w,])" + re.escape(alvo) + (r"(?![\d]|,\d)" if alvo[-1].isdigit() else ""), igualar(escrita)))


def corrigir_busca(pergunta, esperado):
    """esperado None: o assunto não está na base, e o certo é dizer que não sabe."""
    r = resposta.pela_fonte(pergunta)
    if r.texto == resposta.NAO_SEI:
        return r.texto, CERTA if esperado is None else NAO_RESPONDEU
    # a parte escrita pelo modelo, sem a linha da fonte, que poderia conter a resposta
    escrita = r.texto.rsplit("\n", 1)[0]
    certa = esperado is not None and r.fonte and contem(escrita, esperado)
    return r.texto, CERTA if certa else ERRADA


CORRETORES = {"caminho": corrigir_caminho, "contas": corrigir_conta, "busca": corrigir_busca}


def principal():
    sys.stdout.reconfigure(encoding="utf-8")
    nome = sys.argv[1] if len(sys.argv) > 1 else "ajuste"
    if nome not in ("ajuste", "fechada"):
        print(__doc__)
        return 2
    if config.ZIM:
        print("As provas usam a amostra inventada. Apague a variável TALOS_ZIM antes de medir.")
        return 2
    prova = json.loads((AQUI / f"{nome}.json").read_text(encoding="utf-8"))
    linhas = []
    for parte, corretor in CORRETORES.items():
        for pergunta, esperado in prova[parte]:
            inicio = time.time()
            try:
                veio, nota = corretor(pergunta, esperado)
            except SemModelo as erro:
                print(erro)
                return 1
            linhas.append({"parte": parte, "pergunta": pergunta, "esperado": esperado, "veio": veio,
                           "nota": nota, "segundos": round(time.time() - inicio, 1)})
            if nota != CERTA:
                print(f"[{nota}] {pergunta}\n    esperado: {esperado}\n    veio: {veio.splitlines()[0]}")

    print(f"\nProva: {nome}. Modelo: {config.MODELO}.")
    print("| Parte | Certas | Não respondeu | Erradas | Segundos por pergunta |\n|---|---|---|---|---|")
    for parte in CORRETORES:
        desta = [x for x in linhas if x["parte"] == parte]
        quantas = {n: sum(x["nota"] == n for x in desta) for n in (CERTA, NAO_RESPONDEU, ERRADA)}
        tempo = sum(x["segundos"] for x in desta) / len(desta)
        print(f"| {parte} | {quantas[CERTA]} de {len(desta)} | {quantas[NAO_RESPONDEU]} | {quantas[ERRADA]} | {tempo:.1f} |")

    saidas = AQUI / "saidas"
    saidas.mkdir(exist_ok=True)
    arquivo = saidas / f"{nome}-{time.strftime('%Y%m%d-%H%M%S')}.json"
    arquivo.write_text(json.dumps(linhas, ensure_ascii=False, indent=1), encoding="utf-8")
    print(f"\nRespostas inteiras: avaliacao/saidas/{arquivo.name}")
    return 0


if __name__ == "__main__":
    sys.exit(principal())
