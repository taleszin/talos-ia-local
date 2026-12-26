"""Procura o verbete antes de o modelo responder. Lê a amostra em JSON ou uma cópia da Wikipédia em ZIM."""
import html
import json
import re

from . import config
from .texto import sem_acento

VAZIAS = set("a o as os um uma de da do das dos em no na nos nas e que quem qual quais quando onde como por para com "
             "foi era sao ser ter tem teve esta me sobre explique explica fale fala conte conta significa "
             "quantos quantas quanto quanta ano anos pais cidade".split())


def raizes(texto):
    """As palavras que importam, cortadas em 5 letras: 'projetou' e 'projeto' viram a mesma coisa."""
    return {p[:5] for p in re.findall(r"\w+", sem_acento(texto)) if len(p) > 1 and p not in VAZIAS}


def na_amostra(pergunta, verbetes):
    """O verbete cujo título está inteiro na pergunta; senão, o que contém dois terços das palavras dela."""
    procuradas = raizes(pergunta)
    melhor, pontos = None, 0
    for verbete in verbetes:
        titulo, corpo = raizes(verbete["titulo"]), raizes(verbete["titulo"] + " " + verbete["texto"])
        em_comum = len(procuradas & corpo)
        if titulo and titulo <= procuradas:
            nota = 100 + em_comum
        elif len(procuradas) >= 2 and em_comum * 3 >= len(procuradas) * 2:
            nota = em_comum
        else:
            continue
        if nota > pontos:
            melhor, pontos = verbete, nota
    return melhor


def limpar(pagina):
    """Os primeiros parágrafos de uma página HTML, sem marcação."""
    paragrafos = []
    for trecho in re.findall(r"(?s)<p\b.*?</p>", pagina):
        trecho = re.sub(r"(?s)<(style|script|sup)\b.*?</\1>", "", trecho)
        trecho = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", trecho))).strip()
        if len(trecho) > 60:
            paragrafos.append(trecho)
    return "\n".join(paragrafos[:5])[:2500]


def no_zim(pergunta, arquivo):
    """Primeiro o maior pedaço da pergunta que seja título de verbete; depois, a busca do próprio arquivo."""
    try:
        from libzim.reader import Archive  # só quem usa a Wikipédia precisa instalar
        from libzim.search import Query, Searcher
    except ImportError as erro:
        raise RuntimeError("Para ler um arquivo ZIM, rode antes: pip install libzim") from erro
    try:
        acervo = Archive(arquivo)
    except RuntimeError as erro:
        raise RuntimeError(f"Não consegui abrir o arquivo ZIM: {arquivo}") from erro
    palavras = re.findall(r"[\w-]+", pergunta)
    caminhos = []
    for tamanho in range(min(6, len(palavras)), 0, -1):
        for i in range(len(palavras) - tamanho + 1):
            pedaco = palavras[i:i + tamanho]
            if sem_acento(pedaco[0]) in VAZIAS or sem_acento(pedaco[-1]) in VAZIAS:
                continue
            nome = "_".join(pedaco)
            caminhos.append(nome[0].upper() + nome[1:])
    achado = next((c for c in caminhos if acervo.has_entry_by_path(c)), None)
    if not achado:
        termos = " ".join(p for p in palavras if sem_acento(p) not in VAZIAS)
        resultados = Searcher(acervo).search(Query().set_query(termos)).get_results(0, 1)
        achado = next(iter(resultados), None)
        achado = getattr(achado, "path", achado)  # a libzim nova devolve um objeto; a antiga, o caminho
    if not achado:
        return None
    item = acervo.get_entry_by_path(achado).get_item()
    texto = limpar(bytes(item.content).decode("utf-8", "ignore"))
    return {"titulo": item.title, "texto": texto, "obra": "Wikipédia em português"} if texto else None


def procurar(pergunta):
    """{'titulo', 'texto', 'obra'} ou None."""
    if config.ZIM:
        return no_zim(pergunta, config.ZIM)
    amostra = json.loads(config.VERBETES.read_text(encoding="utf-8"))
    verbete = na_amostra(pergunta, amostra["verbetes"])
    return {**verbete, "obra": amostra["obra"]} if verbete else None
