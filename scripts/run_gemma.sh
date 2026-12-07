#!/usr/bin/env bash
set -euo pipefail

# Ejecuta la asociación LMM de GEMMA sobre los archivos ya preparados.
# Requiere: results/gemma/yeast_gemma.{bed,bim,fam}, kinship.cXX.txt,
# covariates.txt. La preparación de esos archivos se documenta en README.md.

PREFIX="results/gemma/yeast_gemma"
KINSHIP="results/gemma/kinship.cXX.txt"
COVAR="results/gemma/covariates.txt"
OUTDIR="results/gemma"

for f in "${PREFIX}.bed" "${PREFIX}.bim" "${PREFIX}.fam" "$KINSHIP" "$COVAR"; do
  if [[ ! -s "$f" ]]; then
    echo "ERROR: falta el archivo requerido: $f" >&2
    exit 1
  fi
done

command -v gemma >/dev/null 2>&1 || {
  echo "ERROR: GEMMA no está disponible en PATH. Activa el entorno yeast-gwas." >&2
  exit 1
}

mkdir -p "$OUTDIR"
gemma \
  -bfile "$PREFIX" \
  -k "$KINSHIP" \
  -c "$COVAR" \
  -lmm 4 \
  -o YPDCAFEIN40_LMM \
  -outdir "$OUTDIR"

echo "Asociación GEMMA terminada: ${OUTDIR}/YPDCAFEIN40_LMM.assoc.txt"
