#!/usr/bin/env python3
"""Importa CSV oficial de uma votação nominal para o formato do MiraPOA."""
import argparse, csv, json, re
from datetime import date
from pathlib import Path

def parse_csv(path, voting_id, source_url, collected_at):
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = list(csv.reader(stream))
    if not rows or len(rows[0]) < 3 or rows[0][0].strip() != "Vereador" or rows[0][1].strip() != "Partido":
        raise ValueError("Cabeçalho CSV oficial não reconhecido")
    header = rows[0][2]
    patterns = {
        "proposition": r"Projeto:\s*(.*?)\s*-\s*PROC\.",
        "process": r"(PROC\.\s*[^-]+)",
        "date": r"Data de votação:\s*(\d{2}/\d{2}/\d{4})",
        "author": r"Autoria:\s*(.*?)\s*-\s*Resultado:",
        "outcome": r"Resultado:\s*(.*?)\s*-\s*Horário",
        "start_time": r"Horário de início:\s*([0-9:]+)",
        "end_time": r"Horário de término:\s*([0-9:]+)",
        "process_url": r"Link para projeto:\s*(https?://\S+)",
    }
    values = {}
    for key, pattern in patterns.items():
        match = re.search(pattern, header, re.I)
        if not match:
            raise ValueError(f"Metadado ausente no cabeçalho: {key}")
        values[key] = match.group(1).strip()
    day, month, year = values["date"].split("/")
    iso_date = f"{year}-{month}-{day}"
    records = []
    for line, row in enumerate(rows[1:], start=2):
        if len(row) != 3:
            raise ValueError(f"Linha {line}: esperado 3 colunas, recebido {len(row)}")
        name, party, vote = (cell.strip() for cell in row)
        if not name or not vote:
            raise ValueError(f"Linha {line}: parlamentar ou voto vazio")
        records.append({
            "voting_id": str(voting_id), "date": iso_date,
            "proposition": values["proposition"], "number": values["process"],
            "author": values["author"], "type": "nominal", "vote": vote,
            "outcome": values["outcome"], "legislator": name, "party": party,
            "start_time": values["start_time"], "end_time": values["end_time"],
            "source_url": source_url,
        })
    allowed = {"Sim", "Não", "Abstenção", "Não votou", "Justificado", "Representação externa"}
    unexpected = sorted({r["vote"] for r in records} - allowed)
    if unexpected:
        raise ValueError("Categorias de voto não reconhecidas: " + ", ".join(unexpected))
    return {
        "source": source_url, "collected_at": collected_at,
        "collection_method": "exportacao_csv_manual_da_fonte_oficial",
        "period": f"Votação nominal de {iso_date}", "count": len(records),
        "notice": "Registros importados de CSV oficial. Ausências, justificativas e representação externa não são votos contrários.",
        "records": records,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("csv_file")
    parser.add_argument("--voting-id", required=True)
    parser.add_argument("--source-url", required=True)
    parser.add_argument("--collected-at", default=date.today().isoformat())
    parser.add_argument("--output", required=True)
    args = parser.parse_args()
    result = parse_csv(args.csv_file, args.voting_id, args.source_url, args.collected_at)
    Path(args.output).write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"Importados {result['count']} registros da votação {args.voting_id}.")

if __name__ == "__main__":
    main()
