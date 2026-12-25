"""Ajudas pequenas para comparar palavras e ler números escritos por gente."""
import math
import re
import unicodedata

EXTENSO = {
    "um": 1, "uma": 1, "dois": 2, "duas": 2, "três": 3, "quatro": 4, "cinco": 5, "seis": 6, "sete": 7,
    "oito": 8, "nove": 9, "dez": 10, "onze": 11, "doze": 12, "quinze": 15, "vinte": 20, "trinta": 30,
    "quarenta": 40, "cinquenta": 50, "cem": 100, "mil": 1000,
    "dúzia": 12, "dúzias": 12, "metade": 2, "dobro": 2, "triplo": 3,
}


def sem_acento(texto):
    partes = unicodedata.normalize("NFD", texto.lower())
    return "".join(letra for letra in partes if unicodedata.category(letra) != "Mn")


def numeros(texto):
    """Os números de uma frase: '1.200', '3,5' e 'três' viram 1200.0, 3.5 e 3.0."""
    texto = re.sub(r"(?<=\d)\.(?=\d{3}(?!\d))", "", texto)
    achados = [float(n.replace(",", ".")) for n in re.findall(r"\d+(?:[.,]\d+)?", texto)]
    achados += [float(EXTENSO[p]) for p in re.findall(r"[a-zà-ÿ]+", texto.lower()) if p in EXTENSO]
    return achados


def mostrar(valor):
    """1234.5 vira '1.234,5'. Valor menor que 1 ganha casas, para 0,001 não aparecer como 0."""
    if float(valor).is_integer():
        return f"{int(valor):,}".replace(",", ".")
    casas = 2 if abs(valor) >= 1 else min(12, 2 - math.floor(math.log10(abs(valor))))
    escrito = f"{valor:,.{casas}f}".rstrip("0").rstrip(".")
    return escrito.translate(str.maketrans(",.", ".,"))
