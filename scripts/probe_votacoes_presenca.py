#!/usr/bin/env python3
"""Diagnostica acessibilidade e estrutura das fontes oficiais de votos, assiduidade e despesas.

Não coleta nem publica dados parlamentares. Registra somente metadados técnicos
(status HTTP, tipo de conteúdo, links e formulários do próprio domínio oficial).
"""
from html.parser import HTMLParser
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen
from urllib.parse import urljoin, urlparse
import socket
import json
from datetime import datetime, timezone

SOURCES = {
    "site_principal_controle": "https://www.camarapoa.rs.gov.br/vereadores",
    "votacoes": "https://votacoes.camarapoa.rs.gov.br/votacoes",
    "assiduidade_exemplo": "https://votacoes.camarapoa.rs.gov.br/assiduidades?sessao_plenaria_id=84817",
    "despesas_gastos_por_favorecido": "https://transparencia.camarapoa.rs.gov.br/despesas/gastos_por_favorecido",
}
ALLOWED_HOSTS = {"votacoes.camarapoa.rs.gov.br", "www.camarapoa.rs.gov.br", "camarapoa.rs.gov.br", "transparencia.camarapoa.rs.gov.br"}
TIMEOUT = 45

class Structure(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links, self.forms, self.scripts = [], [], []
    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == "a" and a.get("href"):
            self.links.append(a["href"])
        elif tag == "form":
            self.forms.append({"action": a.get("action", ""), "method": a.get("method", "get")})
        elif tag == "script" and a.get("src"):
            self.scripts.append(a["src"])

def official_url(base, value):
    absolute = urljoin(base, value)
    parsed = urlparse(absolute)
    return absolute if parsed.scheme == "https" and parsed.hostname in ALLOWED_HOSTS else None

def network_probe(url):
    host = urlparse(url).hostname
    result = {"host": host}
    try:
        addresses = sorted({item[4][0] for item in socket.getaddrinfo(host, 443, type=socket.SOCK_STREAM)})
        result["dns"] = "ok"
        result["resolved_addresses"] = addresses
    except OSError as exc:
        result["dns"] = "failed"
        result["dns_error"] = str(exc)[:200]
        return result
    try:
        with socket.create_connection((host, 443), timeout=8):
            result["tcp_443"] = "connected"
    except OSError as exc:
        result["tcp_443"] = "failed"
        result["tcp_error"] = str(exc)[:200]
    return result

def inspect(name, url):
    req = Request(url, headers={"User-Agent": "MiraPOA-FontePublica/1.0 (+https://github.com/projetoexecuta1-cell/mirapoa)"})
    network = network_probe(url)
    try:
        with urlopen(req, timeout=TIMEOUT) as response:
            body = response.read(2_000_000)
            content_type = response.headers.get("Content-Type", "")
            result = {"source": url, "network": network, "http_status": response.status, "final_url": response.geturl(),
                      "content_type": content_type, "bytes_inspected": len(body)}
            if "html" in content_type.lower() or body.lstrip().lower().startswith((b"<!doctype html", b"<html")):
                parser = Structure()
                parser.feed(body.decode("utf-8", errors="replace"))
                result["links"] = sorted({u for x in parser.links if (u := official_url(response.geturl(), x))})
                result["forms"] = [{"action": official_url(response.geturl(), f["action"]) or response.geturl(),
                                    "method": f["method"]} for f in parser.forms]
                result["scripts"] = sorted({u for x in parser.scripts if (u := official_url(response.geturl(), x))})
            return result
    except (HTTPError, URLError, TimeoutError, OSError) as exc:
        return {"source": url, "network": network, "error": type(exc).__name__, "detail": str(exc)[:240]}

def main():
    report = {"checked_at": datetime.now(timezone.utc).isoformat(), "purpose": "diagnostico_tecnico_sem_coleta_de_dados",
              "results": {name: inspect(name, url) for name, url in SOURCES.items()}}
    rendered = json.dumps(report, ensure_ascii=False, indent=2)
    with open("diagnostico-fontes.json", "w", encoding="utf-8") as output:
        output.write(rendered + "\n")
    print(rendered)

if __name__ == "__main__":
    main()
