import tempfile, unittest, json
from pathlib import Path
from scripts.importar_lote_votacoes import merge_csv_directory

HEADER = """Vereador,Partido,Projeto: PLCE 018/26 - PROC. 0737/26 - Data de votação: 09/12/2026 - Autoria: GOVERNO MUNICIPAL - Resultado: Aprovado - Horário de início: 17:30:41 - Horário de término: 17:32:44 - Link para projeto: http://camarapoa.rs.gov.br/processos/142742
"""

class BatchImportTests(unittest.TestCase):
    def test_importa_varios_arquivos_e_preserva_ids(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "csv"
            folder.mkdir()
            (folder / "votacao_18983.csv").write_text(HEADER + """Vereador A,PT,Sim
""", encoding="utf-8")
            (folder / "votacao_18984.csv").write_text(HEADER + """Vereador B,PSOL,Não votou
""", encoding="utf-8")
            result = merge_csv_directory(folder, collected_at="2026-12-15")
        self.assertEqual(result["voting_count"], 2)
        self.assertEqual(result["count"], 2)
        self.assertEqual(set(result["voting_ids"]), {"18983", "18984"})

    def test_rejeita_conflito_de_registro(self):
        with tempfile.TemporaryDirectory() as tmp:
            folder = Path(tmp) / "csv"
            folder.mkdir()
            (folder / "votacao_18983.csv").write_text(HEADER + """Vereador A,PT,Sim
""", encoding="utf-8")
            existing = Path(tmp) / "existing.json"
            existing.write_text(json.dumps({"records":[{
                "voting_id":"18983","legislator":"Vereador A","party":"PT",
                "date":"2026-12-09","vote":"Não","proposition":"PLCE 018/26",
                "number":"PROC. 0737/26","author":"GOVERNO MUNICIPAL",
                "type":"nominal","outcome":"Aprovado","start_time":"17:30:41",
                "end_time":"17:32:44","source_url":"https://votacoes.camarapoa.rs.gov.br/votacoes/18983"
            }]}), encoding="utf-8")
            with self.assertRaises(ValueError):
                merge_csv_directory(folder, existing, "2026-12-15")

if __name__ == "__main__":
    unittest.main()
