# Interpretación resumida de resultados

## Diseño del análisis

- Organismo: *Saccharomyces cerevisiae*.
- Fenotipo: `YPDCAFEIN40`.
- Muestras después del control de calidad: 965.
- Variantes analizadas: 82,869.
- Modelo: GEMMA, modelo lineal mixto (LMM), opción `-lmm 4`.
- Covariables: intercepto y cinco componentes principales.
- Matriz de parentesco: `kinship.cXX.txt`.

## Calibración y significancia

- λGC de Wald: aproximadamente 1.0288.
- Variantes significativas con FDR < 0.05: 3.
- Variantes significativas con Bonferroni: 1.
- Umbral Bonferroni reportado: 6.033619 × 10⁻⁷.

## SNP candidatos

| SNP | Gen | Cromosoma | Beta | p de Wald | FDR | Bonferroni |
|---|---|---:|---:|---:|---:|---|
| rs69704 | IRA2 | XV | +0.09921811 | 1.003267 × 10⁻⁷ | 0.00831397 | Sí |
| rs50544 | GAA1 | XII | +0.06438512 | 9.314505 × 10⁻⁷ | 0.03339861 | No |
| rs2043 | TOD6 | II | −0.11080700 | 1.209087 × 10⁻⁶ | 0.03339861 | No |

## Interpretación biológica prudente

`IRA2` participa en la regulación negativa de la vía Ras/cAMP, relacionada con crecimiento y respuesta a condiciones ambientales. Por ello, `rs69704` es un candidato de interés para estudiar la respuesta al estrés por cafeína. `GAA1` participa en el anclaje GPI de proteínas y `TOD6` en regulación transcripcional y biogénesis ribosomal.

Estas anotaciones aportan contexto funcional, pero no demuestran que las variantes causen cambios en la respuesta a cafeína. Los alelos están codificados como 1/2 y no se ha establecido su correspondencia con nucleótidos; tampoco se ha determinado el cambio de codón o aminoácido.

## Limitaciones

- La asociación estadística no demuestra causalidad.
- No se ha resuelto la identidad nucleotídica de los alelos codificados 1/2.
- No se ha establecido si los SNP producen cambios sinónimos o no sinónimos.
- El cromosoma/código 17 se excluyó por problemas de missingness; no se afirma aquí una identidad biológica para ese código.
- El flujo de QC y PCA se documenta, pero no todos sus comandos originales están integrados en los scripts reproducibles de este paquete.
