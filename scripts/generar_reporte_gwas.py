#!/usr/bin/env python3
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path.cwd()
GEMMA = ROOT / "results/gemma/YPDCAFEIN40_LMM.assoc.txt"
CORRECTED = ROOT / "results/gemma/YPDCAFEIN40_LMM_corrected.tsv"
EIGENVEC = ROOT / "results/population/yeast_YPDCAFEIN40_pca.eigenvec"
OUT = ROOT / "results/report"

OUT.mkdir(parents=True, exist_ok=True)

for path in (GEMMA, CORRECTED):
    if not path.exists():
        raise FileNotFoundError(f"No encuentro el archivo requerido: {path}")

# Load GEMMA association results and multiple-testing correction results.
assoc = pd.read_csv(GEMMA, sep=r"\s+", comment="#")
corrected = pd.read_csv(CORRECTED, sep=r"\s+")

# Normalize chromosome and position columns.
assoc["chr"] = pd.to_numeric(assoc["chr"], errors="coerce")
assoc["ps"] = pd.to_numeric(assoc["ps"], errors="coerce")
assoc["p_wald"] = pd.to_numeric(assoc["p_wald"], errors="coerce")
assoc = assoc.dropna(subset=["chr", "ps", "p_wald"])
assoc = assoc[(assoc["p_wald"] > 0) & (assoc["p_wald"] <= 1)].copy()

# Keep corrected values from the corrected file.
corrected["FDR"] = pd.to_numeric(corrected["FDR"], errors="coerce")
merged = assoc.merge(
    corrected[["rs", "FDR", "BONFERRONI", "FDR_SIGNIFICANT"]],
    on="rs", how="left", suffixes=("", "_corrected")
)
merged.to_csv(OUT / "GWAS_resultados_completos.tsv", sep="\t", index=False)

# Candidate table: statistical results plus manually verified GFF gene annotation.
gene_map = {
    "rs69704": ("IRA2", "YOL081W", "Cromosoma XV", "Ras GTPase-activating protein"),
    "rs50544": ("GAA1", "YLR088W", "Cromosoma XII", "Subunidad de GPI-anchor transamidase"),
    "rs2043": ("TOD6", "YBL054W", "Cromosoma II", "Factor de transcripción; complejo Rpd3L"),
}
candidate_rows = []
for rs, (gene, locus, chrom_name, function) in gene_map.items():
    row = merged.loc[merged["rs"].astype(str) == rs]
    if row.empty:
        continue
    r = row.iloc[0]
    candidate_rows.append({
        "SNP": rs,
        "Gen": gene,
        "Locus_SGD": locus,
        "Cromosoma": chrom_name,
        "Posicion": int(r["ps"]),
        "Beta": r["beta"],
        "Error_estandar": r["se"],
        "Frecuencia_alelica_af": r["af"],
        "P_Wald": r["p_wald"],
        "FDR": r["FDR"],
        "Bonferroni_significativo": r["BONFERRONI"],
        "FDR_significativo": r["FDR_SIGNIFICANT"],
        "Funcion_anotada": function,
        "Nota": "Alelos codificados como 1/2; no se ha determinado el cambio de nucleotido ni el efecto proteico."
    })

candidates = pd.DataFrame(candidate_rows)
candidates.to_csv(OUT / "GWAS_SNP_candidatos.csv", index=False)

# Manhattan plot.
plot_df = assoc.sort_values(["chr", "ps"]).copy()
chroms = sorted(plot_df["chr"].astype(int).unique())
offsets = {}
running = 0
centers = []
labels = []
for chrom in chroms:
    sub = plot_df[plot_df["chr"] == chrom]
    min_pos, max_pos = sub["ps"].min(), sub["ps"].max()
    offsets[chrom] = running - min_pos
    centers.append((running + max_pos - min_pos) / 2)
    labels.append(str(chrom))
    running += (max_pos - min_pos) + 100000

plot_df["cum_pos"] = plot_df.apply(lambda r: r["ps"] + offsets[int(r["chr"])], axis=1)
plot_df["minus_log10_p"] = -np.log10(plot_df["p_wald"])
plt.figure(figsize=(13, 5))
plt.scatter(plot_df["cum_pos"], plot_df["minus_log10_p"], s=5)
bonf = 0.05 / len(plot_df)
plt.axhline(-np.log10(bonf), linestyle="--", linewidth=1,
            label=f"Bonferroni (p={bonf:.2e})")
plt.xticks(centers, labels)
plt.xlabel("Cromosoma")
plt.ylabel("-log10(p-valor Wald)")
plt.title("GWAS de YPDCAFEIN40 — GEMMA LMM")
plt.legend()
plt.tight_layout()
plt.savefig(OUT / "GWAS_manhattan.png", dpi=300)
plt.close()

# QQ plot.
pvals = np.sort(assoc["p_wald"].to_numpy())
n = len(pvals)
expected = -np.log10((np.arange(1, n + 1) - 0.5) / n)
observed = -np.log10(pvals)
limit = max(float(expected.max()), float(observed.max()))
plt.figure(figsize=(6, 6))
plt.scatter(expected, observed, s=7)
plt.plot([0, limit], [0, limit], linestyle="--", linewidth=1)
plt.xlabel("−log10(p) esperado")
plt.ylabel("−log10(p) observado")
plt.title("QQ plot — GEMMA LMM")
plt.tight_layout()
plt.savefig(OUT / "GWAS_QQ.png", dpi=300)
plt.close()

# PCA scatter plot, if eigenvectors are available.
if EIGENVEC.exists():
    pca = pd.read_csv(EIGENVEC, sep=r"\s+", comment="#", header=None)
    if pca.shape[1] >= 4:
        pca = pca.rename(columns={0: "FID", 1: "IID", 2: "PC1", 3: "PC2"})
        plt.figure(figsize=(7, 6))
        plt.scatter(pca["PC1"], pca["PC2"], s=10)
        plt.xlabel("PC1")
        plt.ylabel("PC2")
        plt.title("PCA de muestras — genotipos después de QC")
        plt.tight_layout()
        plt.savefig(OUT / "PCA_PC1_PC2.png", dpi=300)
        plt.close()
else:
    print(f"Aviso: no encontré {EIGENVEC}; se omitió la figura PCA.")

# Concise text summary.
n_variants = len(assoc)
n_fdr = int((merged["FDR_SIGNIFICANT"].astype(str).str.lower() == "true").sum())
n_bonf = int((merged["BONFERRONI"].astype(str).str.lower() == "true").sum())
with open(OUT / "Resumen_GWAS.txt", "w", encoding="utf-8") as f:
    f.write("REPORTE RESUMIDO GWAS: YPDCAFEIN40\n")
    f.write("Modelo: GEMMA LMM; covariables: intercepto + PC1-PC5; matriz de parentesco.\n")
    f.write(f"Variantes analizadas: {n_variants}\n")
    f.write(f"Variantes FDR < 0.05: {n_fdr}\n")
    f.write(f"Variantes Bonferroni significativas: {n_bonf}\n")
    f.write("Lambda GC Wald reportado durante el análisis: aproximadamente 1.03.\n\n")
    f.write("Candidatos anotados:\n")
    for _, r in candidates.iterrows():
        f.write(f"- {r['SNP']} ({r['Gen']}): beta={r['Beta']}, p={r['P_Wald']}, FDR={r['FDR']}, "
                f"Bonferroni={r['Bonferroni_significativo']}\n")
    f.write("\nPrecauciones: asociación estadística no demuestra causalidad. Los alelos 1/2 no se han "
            "traducido a nucleótidos; no se asigna efecto sinónimo/no sinónimo ni cambio de aminoácido.\n")

print(f"Listo. Resultados guardados en: {OUT}")
for p in sorted(OUT.iterdir()):
    print(f" - {p.name}")
