#!/usr/bin/env bash
set -euo pipefail

SRC="results/report"
FIG="results/figures"
TAB="results/tables"

for f in GWAS_manhattan.png GWAS_QQ.png PCA_PC1_PC2.png; do
  [[ -s "$SRC/$f" ]] || { echo "Falta $SRC/$f" >&2; exit 1; }
done
for f in GWAS_SNP_candidatos.csv GWAS_resultados_completos.tsv; do
  [[ -s "$SRC/$f" ]] || { echo "Falta $SRC/$f" >&2; exit 1; }
done

mkdir -p "$FIG" "$TAB"
cp "$SRC/GWAS_manhattan.png" "$FIG/"
cp "$SRC/GWAS_QQ.png" "$FIG/"
cp "$SRC/PCA_PC1_PC2.png" "$FIG/"
cp "$SRC/GWAS_SNP_candidatos.csv" "$TAB/"
cp "$SRC/GWAS_resultados_completos.tsv" "$TAB/"
cp "$SRC/Resumen_GWAS.txt" "$TAB/" 2>/dev/null || true

echo "Figuras y tablas copiadas a results/figures y results/tables"
