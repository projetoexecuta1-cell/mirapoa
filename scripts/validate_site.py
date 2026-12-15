#!/usr/bin/env python3
"""Valida arquivos estáticos e metadados das bases do MiraPOA."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
import json
import sys

ROOT = Path(__file__).resolve().parents[1]
ALLOWED_HOSTS = {"www.camarapoa.rs.gov.br", "camarapoa.rs.gov.br", "votacoes.camarapoa.rs.gov.br", "transparencia.camarapoa.rs.gov.br"}
OPTIONAL_DATA = {"data/votacoes.json", "data/presenca.json", "data/despesas.json"}

class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.paths = []
    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        for key in ("href", "src"):
            value = attrs.get(key, "")
            if value and not value.startswith(("#", "http://", "https://", "mailto:", "tel:", "javascript:", "data:")):
                self.paths.append(value.split("#", 1)[0].split("?", 1)[0])

def fail(message):
    print("ERRO:", message)
    return False

def main():
    ok = True
    html_files = sorted(ROOT.glob("*.html"))
    if not html_files:
        return 1 if fail("nenhuma página HTML encontrada") else 0
    for page in html_files:
        parser = Links()
        parser.feed(page.read_text(encoding="utf-8"))
        for raw in parser.paths:
            if not raw:
                continue
            target = (page.parent / raw).resolve()
            if not target.exists() and raw not in OPTIONAL_DATA:
                ok = fail(f"{page.name}: referência local inexistente: {raw}") and ok
    for data_file in sorted((ROOT / "data").glob("*.json")):
        try:
            data = json.loads(data_file.read_text(encoding="utf-8"))
        except Exception as exc:
            ok = fail(f"{data_file.relative_to(ROOT)}: JSON inválido: {exc}") and ok
            continue
        if not isinstance(data, dict) or not isinstance(data.get("records"), list):
            ok = fail(f"{data_file.relative_to(ROOT)}: esperado objeto com lista records") and ok
            continue
        source = data.get("source", "")
        host = urlparse(source).hostname
        if host not in ALLOWED_HOSTS:
            ok = fail(f"{data_file.relative_to(ROOT)}: fonte fora da lista institucional: {source}") and ok
        if data.get("count") != len(data["records"]):
            ok = fail(f"{data_file.relative_to(ROOT)}: count não corresponde ao número de registros") and ok
        for index, record in enumerate(data["records"]):
            for field in ("official_url", "photo_url", "profile_url", "listing_url"):
                value = record.get(field) if isinstance(record, dict) else None
                if value:
                    parsed = urlparse(value)
                    if parsed.scheme != "https" or parsed.hostname not in ALLOWED_HOSTS:
                        ok = fail(f"{data_file.relative_to(ROOT)} registro {index}: {field} fora dos domínios oficiais: {value}") and ok
    if ok:
        print(f"OK: {len(html_files)} páginas HTML e bases JSON validadas.")
        print("Bases opcionais ausentes são tratadas como integrações pendentes, não como erro.")
        return 0
    return 1

if __name__ == "__main__":
    sys.exit(main())
