"""Testes do teste das seis correntes. Rodar: python3 -m unittest discover -s kit -v"""
import io
import json
import os
import sys
import tempfile
import unittest
from contextlib import redirect_stdout, redirect_stderr

sys.path.insert(0, os.path.dirname(__file__))
import verificar_app as v  # noqa: E402

EX = os.path.join(os.path.dirname(__file__), "exemplos")


class TestCorrentes(unittest.TestCase):
    def test_app_preso_marca_cota_ponte_e_dados(self):
        r = v.analisar(os.path.join(EX, "app-preso.html"))
        c = r["correntes"]
        self.assertTrue(c["cota"]["presa"])
        self.assertTrue(c["ponte"]["presa"])
        self.assertIn("100 MB", c["artefato"]["porque"])
        self.assertEqual(r["presas"], 5)
        self.assertEqual(r["veredito"], "sair do Claude exige refazer as partes marcadas")
        sinais = {a["sinal"] for a in r["achados"]}
        self.assertIn("guarda dados no armazenamento do Claude", sinais)

    def test_app_livre_so_tem_as_tres_correntes_de_todo_app(self):
        r = v.analisar(os.path.join(EX, "app-livre.html"))
        c = r["correntes"]
        self.assertTrue(c["login"]["presa"] and c["desktop"]["presa"] and c["artefato"]["presa"])
        self.assertFalse(c["cota"]["presa"])
        self.assertFalse(c["ponte"]["presa"])
        self.assertFalse(c["tamanho"]["presa"])
        self.assertEqual(r["presas"], 3)
        self.assertEqual(r["veredito"], "pode sair do Claude sem refazer nada")

    def test_arquivo_grande_prende_no_tamanho(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "index.html"), "w") as f:
                f.write("<p>oi</p>")
            with open(os.path.join(d, "musica.mp3"), "wb") as f:
                f.seek(v.LIMITE_ARQUIVO + 1)
                f.write(b"\0")
            r = v.analisar(d)
            self.assertTrue(r["correntes"]["tamanho"]["presa"])
            self.assertEqual(len(r["grandes"]), 1)

    def test_svg_acima_de_2mb_prende(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.svg"), "w") as f:
                f.write("<svg>" + " " * (v.LIMITE_SVG + 10) + "</svg>")
            self.assertTrue(v.analisar(d)["correntes"]["tamanho"]["presa"])

    def test_caminho_inexistente_sai_2(self):
        err = io.StringIO()
        with redirect_stderr(err):
            self.assertEqual(v.main(["/nao/existe/x.html"]), 2)

    def test_pasta_sem_texto_sai_2(self):
        with tempfile.TemporaryDirectory() as d:
            with open(os.path.join(d, "a.bin"), "wb") as f:
                f.write(b"\0\1")
            with redirect_stderr(io.StringIO()):
                self.assertEqual(v.main([d]), 2)

    def test_json_valido(self):
        out = io.StringIO()
        with redirect_stdout(out):
            self.assertEqual(v.main([os.path.join(EX, "app-preso.html"), "--json"]), 0)
        dado = json.loads(out.getvalue())
        self.assertEqual(dado["presas"], 5)

    def test_texto_legivel_seis_linhas(self):
        out = io.StringIO()
        with redirect_stdout(out):
            v.main([os.path.join(EX, "app-livre.html")])
        linhas = [l for l in out.getvalue().splitlines() if l.strip().startswith("[")]
        self.assertEqual(len(linhas), 6)


if __name__ == "__main__":
    unittest.main()
