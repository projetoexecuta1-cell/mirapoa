#!/usr/bin/env python3
"""Valida uma base de comparecimento extraída de relatórios oficiais da Câmara.

Não transforma ausência de registro em falta e não deriva presença de votos.
"""
import json
import sys
from datetime import date
from pathlib import Path

REQUIRED_TOP = {"source", "collected_at", "collection_method", "period", "records"}
REQUIRED_RECORD = {"session_id", "session_date", "session", "parliamentarian", "status", "report_url"}
DATE_FIELDS = ("collected_at", "session_date")

def validate(data):
    errors = []
    missing = REQUIRED_TOP - set(data)
    if missing:
        errors.append("Campos ausentes no nível da base: " + ", ".join(sorted(missing)))
    if not isinstance(data.get("records"), list):
        errors.append("records deve ser uma lista")
        return errors
    if not data.get("source", "").startswith("https://") or "camarapoa.rs.gov.br" not in data.get("source", ""):
        errors.append("source deve ser URL HTTPS institucional da Câmara")
    try:
        date.fromisoformat(data.get("collected_at", ""))
    except (TypeError, ValueError):
        errors.append("collected_at deve estar em formato AAAA-MM-DD")
    seen = set()
    for index, record in enumerate(data["records"], 1):
        if not isinstance(record, dict):
            errors.append(f"Registro {index}: deve ser objeto")
            continue
        absent = REQUIRED_RECORD - set(record)
        if absent:
            errors.append(f"Registro {index}: campos ausentes: " + ", ".join(sorted(absent)))
            continue
        for field in DATE_FIELDS[1:]:
            try:
                date.fromisoformat(record[field])
            except (TypeError, ValueError):
                errors.append(f"Registro {index}: {field} inválida")
        if not record["session_id"] or not record["parliamentarian"] or not record["status"]:
            errors.append(f"Registro {index}: identificador, parlamentar e status não podem ficar vazios")
        if not record["report_url"].startswith("https://") or "camarapoa.rs.gov.br" not in record["report_url"]:
            errors.append(f"Registro {index}: report_url deve ser fonte HTTPS institucional")
        key = (str(record["session_id"]), record["parliamentarian"].strip().casefold())
        if key in seen:
            errors.append(f"Registro {index}: duplicidade de parlamentar na sessão {record['session_id']}")
        seen.add(key)
    return errors

def main():
    if len(sys.argv) != 2:
        raise SystemExit("Uso: python scripts/validar_presenca.py data/presenca.json")
    path = Path(sys.argv[1])
    data = json.loads(path.read_text(encoding="utf-8"))
    errors = validate(data)
    if errors:
        print("\\n".join(errors))
        raise SystemExit(1)
    print(f"Base válida: {len(data['records'])} registros de presença.")
if __name__ == "__main__":
    main()
