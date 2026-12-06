from __future__ import annotations

import gzip
import re
import urllib.request
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
MATRIX_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE245nnn/GSE245535/suppl/GSE245535_counts_scaled_DESeq_GEO.txt.gz"
SOFT_URL = "https://ftp.ncbi.nlm.nih.gov/geo/series/GSE245nnn/GSE245535/soft/GSE245535_family.soft.gz"
SUPPLEMENT_URL = "https://static-content.springer.com/esm/art%3A10.1038%2Fs41591-024-03075-7/MediaObjects/41591_2024_3075_MOESM3_ESM.xlsx"

MATRIX_PATH = ROOT / "GSE245535_counts_scaled_DESeq_GEO.txt.gz"
SOFT_PATH = ROOT / "GSE245535_family.soft.gz"
SUPPLEMENT_PATH = ROOT / "supplements" / "Supplementary_Tables.xlsx"
OUTPUT_PATH = ROOT / "GSE245535_expression_sample_table.csv"


def download(url: str, path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    with urllib.request.urlopen(url) as response:
        path.write_bytes(response.read())


def parse_family_soft(path: Path) -> dict[str, dict[str, list[str]]]:
    samples: dict[str, dict[str, list[str]]] = {}
    current = None
    with gzip.open(path, "rt", encoding="utf-8", errors="replace") as handle:
        for line in handle:
            line = line.rstrip("\n")
            if line.startswith("^SAMPLE"):
                current = line.split("=", 1)[1].strip()
                samples[current] = {}
            elif current and line.startswith("!Sample_"):
                key, value = line.split("=", 1)
                samples[current].setdefault(key.strip(), []).append(value.strip())
    return samples


def main() -> None:
    download(MATRIX_URL, MATRIX_PATH)
    download(SOFT_URL, SOFT_PATH)
    download(SUPPLEMENT_URL, SUPPLEMENT_PATH)

    raw_columns = []
    with gzip.open(MATRIX_PATH, "rt", encoding="utf-8") as handle:
        raw_columns = handle.readline().rstrip("\n").split("\t")[1:]

    matrix = pd.read_csv(MATRIX_PATH, sep="\t", index_col=0, skiprows=1, compression="gzip")
    matrix.index = matrix.index.astype(str)

    samples = parse_family_soft(SOFT_PATH)
    by_donor: dict[str, dict[str, str]] = {}
    geo_by_donor: dict[str, str] = {}
    for gsm, fields in samples.items():
        title = fields.get("!Sample_title", [""])[0]
        match = re.search(r"\[([^\]]+)\]", title)
        donor = match.group(1).strip() if match else ""
        if not donor:
            continue
        diagnosis = "benign" if "benign pancreatic lesion" in title.lower() else "cancer"
        by_donor[donor] = {"GEO accession": gsm, "diagnosis": diagnosis}
        geo_by_donor[gsm] = donor

    rows = []
    for position, (matrix_column, expression_name) in enumerate(zip(raw_columns, matrix.columns, strict=True), start=1):
        donor = matrix_column
        sample_info = by_donor.get(donor, {})
        gsm = sample_info.get("GEO accession")
        diagnosis = sample_info.get("diagnosis", "unknown")
        rows.append(
            {
                "matrix column": expression_name,
                "GEO accession": gsm,
                "donor ID": donor,
                "diagnosis": diagnosis,
                "outcome": None,
                "source table or sheet": None,
            }
        )

    table = pd.DataFrame(rows)
    table.to_csv(OUTPUT_PATH, index=False)
    print(f"Matrix: {matrix.shape[0]} genes x {matrix.shape[1]} samples")
    print(f"ACOT12 Ensembl ID: ENSG00000172497")
    print(f"ACOT12 present: {any(gene.split('.')[0] == 'ENSG00000172497' for gene in matrix.index)}")
    print(f"Expression samples: {len(table)}")
    print(f"Table: {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
