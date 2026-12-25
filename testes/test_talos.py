"""Testes das partes sem modelo. Rodam em segundos e não precisam do Ollama: python -m unittest"""
import datetime
import json
import unittest
from unittest import mock

from talos import busca, caminho, config, conta, resposta
from talos.texto import mostrar, numeros


def modelo_de_mentira(*formulas):
    """Um 'modelo' que devolve estas fórmulas, uma por chamada."""
    fila = iter(formulas)
    return lambda mensagens, esquema=None, sorte=0: json.dumps({"pede": "", "conta": next(fila), "unidade": "itens"})


class Numeros(unittest.TestCase):
    def test_escrita_brasileira(self):
        self.assertEqual(numeros("1.200 reais e 3,5 quilos"), [1200.0, 3.5])
        self.assertEqual(numeros("três caixas"), [3.0])
        self.assertEqual(mostrar(1234.5), "1.234,5")
        self.assertEqual(mostrar(2520), "2.520")


class Caminho(unittest.TestCase):
    def test_cada_tipo(self):
        for pergunta, esperado in (("Que horas são?", "relogio"), ("Quanto é 9 x 8?", "conta"),
                                   ("Quem projetou a Ponte do Arumã?", "busca"), ("Oi, tudo bem?", "conversa")):
            self.assertEqual(caminho.escolher(pergunta), esperado, pergunta)

    def test_data_periodo_e_telefone_nao_sao_conta(self):
        for pergunta in ("Quem venceu a guerra de 1914-1918?", "O que aconteceu em 25/12/1990?", "Meu telefone é 99999-1234"):
            self.assertNotEqual(caminho.escolher(pergunta), "conta", pergunta)
        for pergunta in ("12 x 7", "Qual é 12 x 7?", "Quanto é 25/5?", "Calcule 9 - 4"):
            self.assertEqual(caminho.escolher(pergunta), "conta", pergunta)

    def test_relogio(self):
        natal = datetime.datetime(2030, 12, 25, 9, 5)
        self.assertEqual(caminho.relogio("Que dia é hoje?", natal), "Hoje é quarta-feira, 25 de dezembro de 2030.")
        self.assertEqual(caminho.relogio("Que horas são?", natal), "São 09:05.")
        self.assertEqual(caminho.relogio("Qual a data de amanhã?", natal), "Amanhã é quinta-feira, 26 de dezembro de 2030.")


class Calculadora(unittest.TestCase):
    def test_calcula(self):
        self.assertEqual(conta.calcular("12 * 5 - 8"), 52)
        self.assertEqual(conta.calcular("cima(40 / 6)"), 7)
        self.assertEqual(conta.arrumar("3,5 x 2"), "3.5 * 2")

    def test_recusa_o_que_nao_e_conta(self):
        for formula in ("__import__('os')", "open('x')", "x + 1", "9 ** 999", "(-1) ** 0.5", "(1).real"):
            with self.assertRaises((ValueError, SyntaxError), msg=formula):
                conta.calcular(formula)

    def test_sinal_na_frente_e_valor_pequeno(self):
        self.assertEqual(conta.resolver("-5 + 3")[1], -2)
        self.assertEqual(conta.resolver("(3+4)*2")[1], 14)
        self.assertEqual(mostrar(0.001), "0,001")
        self.assertEqual(mostrar(0.008), "0,008")

    def test_coisa_que_nao_se_divide(self):
        self.assertEqual(conta.inteira("150 / 44", "Quantos ônibus são precisos para 150 pessoas?"), "cima(150 / 44)")
        self.assertEqual(conta.inteira("baixo(150 / 44)", "Quantos ônibus são precisos para 150 pessoas?"), "cima(150 / 44)")
        self.assertEqual(conta.inteira("5 / 2", "Quantos litros são precisos?"), "5 / 2")

    def test_numero_inventado(self):
        self.assertEqual(conta.inventados("80 * (1 - 10/100)", "80 reais com 10% de desconto"), [])
        self.assertEqual(conta.inventados("80 * 3", "80 reais com 10% de desconto"), [3.0])


class DoisJeitos(unittest.TestCase):
    pergunta = "Um pacote tem 12 biscoitos. Comprei 5 e comi 8. Quantos sobraram?"

    def test_bateram(self):
        self.assertEqual(conta.resolver(self.pergunta, modelo_de_mentira("12 * 5 - 8", "5 * 12 - 8"))[1], 52)

    def test_desempate(self):
        self.assertEqual(conta.resolver(self.pergunta, modelo_de_mentira("12 * 5 + 8", "12 * 5 - 8", "5 * 12 - 8"))[1], 52)

    def test_nao_fechou(self):
        formulas = ("12 * 5 + 8", "12 * 5 - 8", "12 + 5", "12 * 8", "5 * 8")
        texto, valor = conta.resolver(self.pergunta, modelo_de_mentira(*formulas))
        self.assertIsNone(valor)
        self.assertIn("não fechou", texto)


class Busca(unittest.TestCase):
    verbetes = json.loads(config.RAIZ.joinpath("dados", "verbetes.json").read_text(encoding="utf-8"))["verbetes"]

    def test_acha_pelo_titulo_e_pelo_texto(self):
        self.assertEqual(busca.na_amostra("Quem projetou a ponte do arumã?", self.verbetes)["titulo"], "Ponte do Arumã")
        self.assertEqual(busca.na_amostra("Qual engenheira projetou o farol de Itaquém?", self.verbetes)["titulo"], "Odila Venturim")

    def test_nome_desconhecido(self):
        self.assertIsNone(busca.na_amostra("Quem foi Zulmiro Pantaleque?", self.verbetes))

    def test_sem_verbete_e_sem_certeza_diz_que_nao_sabe(self):
        with mock.patch.object(resposta.busca, "procurar", return_value=None), \
                mock.patch.object(resposta, "gerar", return_value="NAO SEI."):
            self.assertEqual(resposta.pela_fonte("Quem foi Zulmiro Pantaleque?").texto, resposta.NAO_SEI)


if __name__ == "__main__":
    unittest.main()
