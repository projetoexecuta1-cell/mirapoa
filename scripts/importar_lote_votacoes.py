#!/usr/bin/env python3
"""Consolida vários CSVs oficiais de votações nominais em uma base única."""
import argparse, json, re
from datetime import date
from pathlib import Path
from scripts.importar_votacao_csv import parse_csv

def voting_id_from_filename(path):
    matches = re.findall(r"(\d+)", path.stem)
    if not matches:
        raise ValueError(f"Nome do arquivo deve conter o ID da votação: {path.name}")
    return matches[-1]

def merge_csv_directory(directory, existing=None, collected_at=None):
    collected_at = collected_at or date.today().isoformat()
    by_key = {}
    if existing and Path(existing).exists():
        prior = json.loads(Path(existing).read_text(encoding="utf-8"))
        for record in prior.get("records", []):
            by_key[(str(record["voting_id"]), record["legislator"].casefold())] = record
    files = sorted(Path(directory).glob("*.csv"))
    if not files:
        raise ValueError("Nenhum arquivo CSV encontrado no diretório")
    imported_ids = []
    for file in files:
        voting_id = voting_id_from_filename(file)
        source_url = f"https://votacoes.camarapoa.rs.gov.br/votacoes/{voting_id}"
        parsed = parse_csv(file, voting_id, source_url, collected_at)
        imported_ids.append(voting_id)
        for record in parsed["records"]:
            key = (str(voting_id), record["legislator"].casefold())
            previous = by_key.get(key)
            if previous:
                mismatches = [field for field, value in record.items()
                              if field in previous and previous[field] != value]
                if mismatches:
                    raise ValueError(f"Conflito para votação {voting_id}, parlamentar {record['legislator']}: {', '.join(mismatches)}")
                # Mantém campos complementares já validados na base existente.
            else:
                by_key[key] = record
    records = sorted(by_key.values(), key=lambda r: (r["date"], int(r["voting_id"]), r["legislator"].casefold()), reverse=True)
    ids = sorted({str(r["voting_id"]) for r in records}, key=int)
    return {
        "source": "https://votacoes.camarapoa.rs.gov.br/votacoes",
        "collected_at": collected_at,
        "collection_method": "importacao_em_lote_de_exportacoes_csv_oficiais",
        "period": f"{len(ids)} votação(ões) nominal(is), de {min(r['date'] for r in records)} a {max(r['date'] for r in records)}",
        "count": len(records),
        "voting_count": len(ids),
        "voting_ids": ids,
        "notice": "Base formada por arquivos CSV exportados manualmente do portal oficial. A cobertura depende dos arquivos fornecidos; não representa automaticamente todas as votações do portal.",
        "records": records,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("directory")
    parser.add_argument("--existing")
    parser.add_argument("--collected-at", default=date.today().isoformat())
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    data = merge_csv_directory(args.directory, args.existing, args.collected_at)
    Path(args.output).write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Consolidados {data['count']} votos de {data['voting_count']} votação(ões).")

if __name__ == "__main__":
    main()
