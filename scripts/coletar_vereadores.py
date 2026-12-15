#!/usr/bin/env python3
"""Coleta mínima da lista pública de vereadores da Câmara de Porto Alegre."""
from datetime import datetime, timezone
from html.parser import HTMLParser
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
import json
import re
import socket
import time

SOURCE = "https://www.camarapoa.rs.gov.br/vereadores"
OUTPUT = Path("data/vereadores.json")
PROFILE = re.compile(r"^/vereadores/[a-z0-9-]+/?$", re.I)
RECORD = re.compile(r"^(.*?)\\s*\\(([^()]*)\\)\\s*(?:Substituindo\\s+(.*))?$", re.I)
MAX_ATTEMPTS = 5
REQUEST_TIMEOUT = 45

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

def download_source():
    req = Request(SOURCE, headers={
        "User-Agent": "MiraPOA/1.0 (public-interest civic data; source attribution)",
        "Accept": "text/html",
        "Connection": "close",
    })
    for attempt in range(1, MAX_ATTEMPTS + 1):
        try:
            print(f"Acessando fonte oficial (tentativa {attempt}/{MAX_ATTEMPTS})...")
            with urlopen(req, timeout=REQUEST_TIMEOUT) as response:
                if response.status != 200:
                    raise RuntimeError(f"Fonte oficial retornou HTTP {response.status}")
                body = response.read()
                if not body:
                    raise RuntimeError("A fonte oficial retornou uma resposta vazia.")
                return body.decode("utf-8", "replace")
        except HTTPError as exc:
            if exc.code < 500 or attempt == MAX_ATTEMPTS:
                raise RuntimeError(f"Fonte oficial retornou HTTP {exc.code}") from exc
            error = exc
        except (URLError, TimeoutError, socket.timeout, ConnectionError) as exc:
            error = exc
            if attempt == MAX_ATTEMPTS:
                raise RuntimeError(f"Não foi possível acessar a fonte oficial após {MAX_ATTEMPTS} tentativas: {error}") from exc
        delay = min(10 * (2 ** (attempt - 1)), 60)
        print(f"Falha temporária: {error}. Nova tentativa em {delay}s.")
        time.sleep(delay)
    raise RuntimeError("Falha inesperada ao consultar a fonte oficial.")

def main():
    html = download_source()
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
    OUTPUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + "\\n", encoding="utf-8")
    print(f"Registros públicos coletados: {len(records)}")
    print("Campos: nome, partido, perfil oficial, seção da lista e substituído (quando indicado).")

if __name__ == "__main__":
    main()
