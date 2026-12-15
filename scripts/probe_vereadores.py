#!/usr/bin/env python3
"""Probe seguro da API pública de vereadores: registra estrutura, nunca valores pessoais."""
import json
import urllib.request
import urllib.error

URL = "https://portal-api.camarapoa.rs.gov.br/v1/vereadores.json"

def main():
    request = urllib.request.Request(URL, headers={"User-Agent": "MiraPOA-Research/1.0", "Accept": "application/json"})
    try:
        with urllib.request.urlopen(request, timeout=25) as response:
            body = response.read()
            print(f"HTTP_STATUS={response.status}")
            print(f"CONTENT_TYPE={response.headers.get('Content-Type', '')}")
        try:
            data = json.loads(body.decode("utf-8-sig"))
        except Exception as exc:
            print(f"JSON_PARSE_ERROR={type(exc).__name__}")
            return 1
        print(f"ROOT_TYPE={type(data).__name__}")
        if isinstance(data, dict):
            print("ROOT_KEYS=" + ",".join(sorted(map(str, data.keys()))))
            records = next((v for v in data.values() if isinstance(v, list)), None)
        elif isinstance(data, list):
            records = data
        else:
            records = None
        if records is None:
            print("RECORDS=not_detected")
            return 0
        print(f"RECORD_COUNT={len(records)}")
        if records and isinstance(records[0], dict):
            print("RECORD_KEYS=" + ",".join(sorted(map(str, records[0].keys()))))
            # Nunca imprimir valores nem o conteúdo integral: a resposta pode conter CPF,
            # e-mail, matrícula ou outros dados pessoais.
        return 0
    except urllib.error.HTTPError as exc:
        print(f"HTTP_STATUS={exc.code}")
        print("FETCH_ERROR=HTTPError")
        return 1
    except Exception as exc:
        print(f"FETCH_ERROR={type(exc).__name__}")
        return 1

if __name__ == "__main__":
    raise SystemExit(main())
