# Diagramas DAG del proyecto

## Flujo principal: GWAS de YPDCAFEIN40

```mermaid
flowchart TD
    A["Matriz de genotipos PLINK publicada"] --> C["Preparación y correspondencia de muestras"]
    B["Matriz de fenotipos phenoMatrix.tab.gz"] --> C
    C --> D["Control de calidad de muestras y variantes"]
    D --> E["Conjunto final: 965 muestras y 82,869 variantes"]
    E --> F["Poda LD y PCA"]
    E --> G["Matriz de parentesco"]
    F --> H["Covariables: intercepto + PC1-PC5"]
    G --> I["GEMMA LMM"]
    H --> I
    I --> J["Resultados de asociación"]
    J --> K["Corrección por pruebas múltiples"]
    K --> L["Anotación de SNP candidatos"]
    L --> M["Tablas, figuras y reporte"]
```

## Flujo de generación del reporte

```mermaid
flowchart TD
    A["GEMMA: YPDCAFEIN40_LMM.assoc.txt"] --> C["generar_reporte_gwas.py"]
    B["Tabla corregida: YPDCAFEIN40_LMM_corrected.tsv"] --> C
    D["PCA: yeast_YPDCAFEIN40_pca.eigenvec"] --> C
    C --> E["GWAS_manhattan.png"]
    C --> F["GWAS_QQ.png"]
    C --> G["PCA_PC1_PC2.png"]
    C --> H["GWAS_SNP_candidatos.csv"]
    C --> I["GWAS_resultados_completos.tsv"]
    C --> J["Resumen_GWAS.txt"]
```

**Nota de reproducibilidad:** el DAG representa el flujo científico documentado. Los pasos de QC, PCA, cálculo de parentesco, corrección múltiple y anotación se realizaron durante el proyecto, pero los scripts históricos actualmente presentes no automatizan todos esos pasos para `YPDCAFEIN40`. No deben confundirse con el script de análisis GEMMA incluido aquí.
