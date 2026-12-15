#!/usr/bin/env python3
"""Coleta mínima da lista pública de vereadores da Câmara de Porto Alegre."""
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.request import Request, urlopen
import json
import re

SOURCE = "https://www.camarapoa.rs.gov.br/vereadores"
OUTPUT = Path("data/vereadores.json")
PROFILE = re.compile(r"^/vereadores/[a-z0-9-]+/?$", re.I)
RECORD = re.compile(r"^(.*?)\s*\(([^()]*)\)\s*(?:Substituindo\s+(.*))?$", re.I)

class PageParser(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.heading = ""
        self.capture_heading = False
        self.anchor = None
        self.items = []

    def handle_starttag(self, tag, attrs):
        attrs = dict(attrs)
        if tag in ("h1", "h2", "h3"):
            self.capture_heading = True
            self.heading = ""
        if tag == "a" and attrs.get("href") and PROFILE.match(attrs["href"]):
            self.anchor = {"href": attrs["href"], "text": ""}

    def handle_endtag(self, tag):
        if tag in ("h1", "h2", "h3"):
            self.capture_heading = False
        if tag == "a" and self.anchor:
            text = " ".join(self.anchor["text"].split())
            match = RECORD.match(text)
            if match:
                name, party, replaces = match.groups()
                self.items.append({
                    "name": name.strip(),
                    "party": party.strip(),
                    "profile_url": "https://www.camarapoa.rs.gov.br" + self.anchor["href"],
                    "list_section": "licenca" if "licença" in self.heading.casefold() else "lista_principal",
                    "replacing": replaces.strip() if replaces else None,
                })
            self.anchor = None

    def handle_data(self, data):
        if self.capture_heading:
            self.heading += data
        if self.anchor is not None:
            self.anchor["text"] += data

def main():
    req = Request(SOURCE, headers={"User-Agent": "MiraPOA/1.0 (public-interest civic data; source attribution)", "Accept": "text/html"})
    with urlopen(req, timeout=30) as response:
        if response.status != 200:
            raise RuntimeError(f"Fonte oficial retornou HTTP {response.status}")
        html = response.read().decode("utf-8", "replace")
    parser = PageParser()
    parser.feed(html)
    if not parser.items:
        raise RuntimeError("Nenhum perfil parlamentar reconhecido; arquivo anterior preservado.")
    # Deduplicação por URL; não coleta e-mail, telefone, documento ou conteúdo biográfico.
    unique = {item["profile_url"]: item for item in parser.items}
    records = sorted(unique.values(), key=lambda x: x["name"].casefold())
    payload = {
        "source": SOURCE,
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "count": len(records),
        "records": records,
        "notice": "Retrato da página oficial no momento da coleta; não representa histórico completo de mandatos.",
    }
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Registros públicos coletados: {len(records)}")
    print("Campos: nome, partido, perfil oficial, seção da lista e substituído (quando indicado).")

if __name__ == "__main__":
    main()
