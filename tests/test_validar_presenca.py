import unittest
from scripts.validar_presenca import validate

class PresenceValidationTests(unittest.TestCase):
    def base(self):
        return {
            "source":"https://votacoes.camarapoa.rs.gov.br/assiduidades?sessao_plenaria_id=84817",
            "collected_at":"2026-12-15",
            "collection_method":"captura_de_relatorio_oficial",
            "period":"Sessão de teste",
            "records":[{
                "session_id":"84817","session_date":"2026-12-09",
                "session":"Sessão plenária","parliamentarian":"Vereador Exemplo",
                "status":"Presente","report_url":"https://votacoes.camarapoa.rs.gov.br/assiduidades?sessao_plenaria_id=84817"
            }]
        }
    def test_aceita_registro_completo(self):
        self.assertEqual(validate(self.base()), [])
    def test_rejeita_url_externa(self):
        data=self.base()
        data["records"][0]["report_url"]="https://example.com/report"
        self.assertTrue(any("institucional" in e for e in validate(data)))
    def test_rejeita_duplicidade_na_mesma_sessao(self):
        data=self.base()
        data["records"].append(dict(data["records"][0]))
        self.assertTrue(any("duplicidade" in e for e in validate(data)))
    def test_nao_exige_status_padronizado(self):
        data=self.base()
        data["records"][0]["status"]="Justificativa registrada conforme relatório"
        self.assertEqual(validate(data), [])

if __name__ == "__main__":
    unittest.main()
