# GWAS de `YPDCAFEIN40` en *Saccharomyces cerevisiae*

Análisis de asociación del fenotipo cuantitativo `YPDCAFEIN40` en levadura, utilizando genotipos PLINK, control de estructura poblacional y un modelo lineal mixto (LMM) implementado en GEMMA.

## Resumen

| Característica | Resultado |
|---|---:|
| Organismo | *Saccharomyces cerevisiae* |
| Fenotipo | `YPDCAFEIN40` |
| Muestras finales | 965 |
| Variantes finales | 82,869 |
| Modelo | GEMMA LMM (`-lmm 4`) |
| Covariables | Intercepto + PC1–PC5 |
| λGC de Wald | 1.0288 |
| SNP con FDR < 0.05 | 3 |
| SNP con Bonferroni | 1 |

## Resultados principales

| SNP | Gen | Beta | p de Wald | FDR | Bonferroni |
|---|---|---:|---:|---:|---|
| rs69704 | IRA2 | +0.09921811 | 1.003267e-7 | 0.00831397 | Sí |
| rs50544 | GAA1 | +0.06438512 | 9.314505e-7 | 0.03339861 | No |
| rs2043 | TOD6 | −0.11080700 | 1.209087e-6 | 0.03339861 | No |

Los tres SNP superaron el umbral FDR de 0.05. `rs69704` fue el único que superó Bonferroni. `IRA2` es un candidato de interés por su participación en la regulación de Ras/cAMP, pero los resultados no demuestran causalidad ni una función directa en la respuesta a cafeína. Los alelos permanecen codificados como 1/2; no se ha determinado su identidad nucleotídica ni su efecto proteico.

## Figuras

Las figuras se guardan en `results/figures/`. Después de ejecutar `scripts/copy_report_assets.sh`, se mostrarán aquí:

### Manhattan plot

![Manhattan plot](results/figures/GWAS_manhattan.png)

### QQ plot

![QQ plot](results/figures/GWAS_QQ.png)

### PCA: PC1 frente a PC2

![PCA PC1 PC2](results/figures/PCA_PC1_PC2.png)

## Estructura del repositorio

```text
.
├── README.md
├── environment.yml
├── .gitignore
├── scripts/
│   ├── run_gemma.sh
│   ├── generar_reporte_gwas.py
│   └── copy_report_assets.sh
├── docs/
│   ├── pipeline_DAG.md
│   └── interpretacion_resultados.md
└── results/
    ├── figures/
    └── tables/
```

## Requisitos

- Linux x86_64 (entorno utilizado para el análisis).
- Conda o Miniforge.
- PLINK 2.0.0-b.1.4 para preparación/QC y análisis de estructura poblacional.
- GEMMA 0.98.5.
- Python 3.11 con pandas, NumPy, Matplotlib y SciPy.

Crear el entorno Python:

```bash
conda env create -f environment.yml
conda activate yeast-gwas
```

PLINK2 y GEMMA deben estar instalados y disponibles en `PATH`. En el entorno utilizado se verificaron con:

```bash
which plink2
plink2 --version
which gemma
gemma
```

> Nota: el comando de versión de GEMMA no utiliza `-version`; al ejecutarlo sin argumentos muestra su versión y opciones.

## Datos de entrada

Los archivos originales utilizados fueron:

- `data/published_variants/1011GWAS_matrix.bed`
- `data/published_variants/1011GWAS_matrix.bim`
- `data/published_variants/1011GWAS_matrix.fam`
- `data/phenotypes/phenoMatrix.tab.gz`
- Referencia genómica y anotación en `data/reference/`.

Los datos originales y archivos grandes no se incluyen en este repositorio. Deben obtenerse de sus fuentes correspondientes y colocarse en las rutas indicadas. Verifica las condiciones de uso y citación de los datos originales antes de redistribuirlos.

## Ejecución de la asociación GEMMA

El script `scripts/run_gemma.sh` ejecuta la etapa de asociación sobre los archivos ya preparados. Desde la raíz del proyecto:

```bash
conda activate yeast-gwas
bash scripts/run_gemma.sh
```

Requiere que existan previamente:

```text
results/gemma/yeast_gemma.bed
results/gemma/yeast_gemma.bim
results/gemma/yeast_gemma.fam
results/gemma/kinship.cXX.txt
results/gemma/covariates.txt
```

El modelo utiliza cinco PCs como covariables y la matriz de parentesco. Los pasos de control de calidad, poda LD, PCA y cálculo de parentesco se describen en `docs/pipeline_DAG.md`; no se afirma que todos estén automatizados por los scripts incluidos en este repositorio.

## Generar el reporte y copiar las figuras

El script de reporte requiere los resultados de GEMMA, la tabla de corrección múltiple y los eigenvectores del PCA:

```bash
python scripts/generar_reporte_gwas.py
bash scripts/copy_report_assets.sh
```

Entradas esperadas:

```text
results/gemma/YPDCAFEIN40_LMM.assoc.txt
results/gemma/YPDCAFEIN40_LMM_corrected.tsv
results/population/yeast_YPDCAFEIN40_pca.eigenvec
```

Salidas principales:

```text
results/report/GWAS_manhattan.png
results/report/GWAS_QQ.png
results/report/PCA_PC1_PC2.png
results/report/GWAS_SNP_candidatos.csv
results/report/GWAS_resultados_completos.tsv
results/report/Resumen_GWAS.txt
```

El script `copy_report_assets.sh` copia las figuras y tablas a las carpetas versionables `results/figures/` y `results/tables/`.

## Diagramas DAG

Los diagramas Mermaid del flujo principal y de generación del reporte se encuentran en [`docs/pipeline_DAG.md`](docs/pipeline_DAG.md).

## Limitaciones y reproducibilidad

Este repositorio distingue entre el flujo final GEMMA y scripts históricos de otras etapas (FASTQ, alineamiento y un análisis PLINK2 anterior basado en `stress_growth`). Estos últimos no se presentan como si hubieran generado el resultado final `YPDCAFEIN40`. Consulta `docs/interpretacion_resultados.md` para las limitaciones estadísticas y funcionales.

## Licencia y atribución

Antes de asignar una licencia al repositorio, confirma los derechos de redistribución del conjunto de datos, la referencia y cualquier anotación externa. La publicación del código no implica que los datos originales puedan redistribuirse.
