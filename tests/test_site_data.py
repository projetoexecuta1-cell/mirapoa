#!/usr/bin/env python3
"""Testes de integridade específicos das bases públicas do MiraPOA."""
import json
import unittest
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parents[1]
ALLOWED = {"www.camarapoa.rs.gov.br", "camarapoa.rs.gov.br",
           "votacoes.camarapoa.rs.gov.br", "transparencia.camarapoa.rs.gov.br"}

def load(name):
    return json.loads((ROOT / "data" / name).read_text(encoding="utf-8"))

class PublicDataTests(unittest.TestCase):

    def test_public_bases_do_not_contain_sensitive_contact_fields(self):
        forbidden = {"cpf", "rg", "email", "e_mail", "telefone", "celular",
                     "endereco_residencial", "dados_bancarios", "matricula"}
        def walk(value, path="root"):
            if isinstance(value, dict):
                for key, child in value.items():
                    self.assertNotIn(key.lower(), forbidden, f"campo sensível em {path}.{key}")
                    walk(child, f"{path}.{key}")
            elif isinstance(value, list):
                for index, child in enumerate(value):
                    walk(child, f"{path}[{index}]")
        for name in ("vereadores.json", "projetos.json", "comissoes.json", "votacoes.json"):
            with self.subTest(base=name):
                walk(load(name))

    def test_base_metadata_is_present_and_source_is_official(self):
        for name in ("vereadores.json", "projetos.json", "comissoes.json"):
            with self.subTest(base=name):
                data = load(name)
                self.assertTrue(data.get("source"), name)
                self.assertTrue(data.get("collected_at"), name)
                parsed = urlparse(data["source"])
                self.assertEqual(parsed.scheme, "https")
                self.assertIn(parsed.hostname, ALLOWED)
                self.assertGreater(len(data.get("period", "")), 10)

    def test_projects_have_official_process_links(self):
        data = load("projetos.json")
        self.assertEqual(data["count"], len(data["records"]))
        self.assertEqual(len(data["records"]), 10)
        for record in data["records"]:
            self.assertTrue(record.get("official_url"), record["number"])
            parsed = urlparse(record["official_url"])
            self.assertEqual(parsed.scheme, "https")
            self.assertIn(parsed.hostname, ALLOWED)
            self.assertIn("/processos/", parsed.path)

    def test_committees_have_valid_counts_and_official_links(self):
        data = load("comissoes.json")
        self.assertEqual(data["count"], len(data["records"]))
        self.assertEqual(len(data["records"]), 32)
        linked = [r for r in data["records"] if r.get("official_url")]
        self.assertEqual(len(linked), 4)
        for record in linked:
            parsed = urlparse(record["official_url"])
            self.assertEqual(parsed.scheme, "https")
            self.assertEqual(parsed.hostname, "www.camarapoa.rs.gov.br")
            self.assertIn("/reunioes_de_comissoes/", parsed.path)

    def test_councillor_photos_are_official_and_flagged(self):
        data = load("vereadores.json")
        self.assertEqual(data["count"], len(data["records"]))
        photos = [r for r in data["records"] if r.get("photo_url")]
        self.assertGreaterEqual(len(photos), 1)
        for record in photos:
            parsed = urlparse(record["photo_url"])
            self.assertEqual(parsed.scheme, "https")
            self.assertEqual(parsed.hostname, "www.camarapoa.rs.gov.br")
            self.assertTrue(record.get("photo_verified"), record["name"])

    def test_imported_vote_csv_is_valid_and_other_modules_remain_empty(self):
        data = load("votacoes.json")
        self.assertEqual(data["count"], len(data["records"]))
        self.assertEqual(data["count"], 35)
        self.assertEqual({r["voting_id"] for r in data["records"]}, {"18983"})
        self.assertEqual(sum(r["vote"] == "Sim" for r in data["records"]), 20)
        self.assertEqual(sum(r["vote"] == "Não" for r in data["records"]), 9)
        self.assertEqual(sum(r["vote"] == "Não votou" for r in data["records"]), 3)
        for name in ("presenca.json", "despesas.json"):
            self.assertFalse((ROOT / "data" / name).exists(),
                             f"{name} só deve existir após extração validada")

if __name__ == "__main__":
    unittest.main(verbosity=2)
