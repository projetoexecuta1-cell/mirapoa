import tempfile, unittest
from pathlib import Path
from scripts.importar_votacao_csv import parse_csv

class ImportVotacaoTests(unittest.TestCase):
    def test_importa_registros_e_preserva_status(self):
        csv_text = (
            "Vereador,Partido,Projeto: PLCE 018/26 - PROC. 0737/26 - Data de votação: 09/12/2026 - "
            "Autoria: GOVERNO MUNICIPAL - Resultado: Aprovado - Horário de início: 17:30:41 - "
            "Horário de término: 17:32:44 - Link para projeto: http://camarapoa.rs.gov.br/processos/142742\n"
            "Vereador A,PT,Sim\nVereador B,PSOL,Não votou\nVereador C,PL,Justificado\n"
        )
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "votos.csv"
            path.write_text(csv_text, encoding="utf-8")
            data = parse_csv(path, "18983", "https://votacoes.camarapoa.rs.gov.br/votacoes/18983", "2026-12-15")
        self.assertEqual(data["count"], 3)
        self.assertEqual(data["records"][0]["date"], "2026-12-09")
        self.assertEqual(data["records"][1]["vote"], "Não votou")
        self.assertEqual(data["records"][2]["vote"], "Justificado")

    def test_rejeita_cabecalho_invalido(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "bad.csv"
            path.write_text("nome,partido,voto\nA,PT,Sim\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                parse_csv(path, "1", "https://votacoes.camarapoa.rs.gov.br/votacoes/1", "2026-12-15")

if __name__ == "__main__":
    unittest.main()
