import unittest

from scripts.coletar_vereadores import PageParser


class ParserTests(unittest.TestCase):
    def test_extracts_parliamentary_name_party_and_substitution(self):
        html = """
        <h2>Vereadores</h2>
        <a href="/vereadores/joao-silva">João Silva (PT) Substituindo Maria Souza</a>
        """
        parser = PageParser()
        parser.feed(html)
        self.assertEqual(len(parser.items), 1)
        item = parser.items[0]
        self.assertEqual(item["name"], "João Silva")
        self.assertEqual(item["party"], "PT")
        self.assertEqual(item["replacing"], "Maria Souza")
        self.assertEqual(item["list_section"], "lista_principal")

    def test_marks_leave_section(self):
        html = """
        <h2>Atualmente em Licença</h2>
        <a href="/vereadores/maria-souza">Maria Souza (PSOL)</a>
        """
        parser = PageParser()
        parser.feed(html)
        self.assertEqual(len(parser.items), 1)
        self.assertEqual(parser.items[0]["list_section"], "licenca")

    def test_ignores_unrecognized_links(self):
        html = '<a href="/vereadores">Vereadores</a><a href="/noticias/1">Notícia</a>'
        parser = PageParser()
        parser.feed(html)
        self.assertEqual(parser.items, [])


if __name__ == "__main__":
    unittest.main()
