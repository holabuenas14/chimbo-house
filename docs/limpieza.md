# Limpieza de los datos

## Origen y reproducibilidad

- Entrada: `datos/crudo/encuesta.csv` (el archivo crudo no se modifica).
- Salida: `datos/limpio/encuesta_limpia.csv`.
- Script: `analisis/03_limpieza.py`.
- Delimitador de entrada: punto y coma (`;`); separador decimal de entrada: coma (`,`).

## Procedimiento

1. Se leyeron los encabezados originales y se renombraron `Años__ESTANDAR` a `anio` y `Value (Datos)` a `valor`.
2. Se convirtió la columna `anio` a entero anulable (`Int64`), conservándola como año temporal y no como categoría nominal.
3. La columna `valor` se interpretó con coma decimal y se convirtió a tipo numérico.
4. No se eliminaron ni imputaron valores, no se añadieron años ni se trataron observaciones como atípicas para excluirlas.

## Comprobaciones

- Filas de entrada y salida: 65.
- Filas duplicadas detectadas en la entrada: 0; no se eliminaron.
- Valores vacíos en la entrada: 0; no se imputaron.
- Columnas de entrada: `Años__ESTANDAR`, `Value (Datos)`.
- Columnas de salida: `anio`, `valor`.

La unidad, el significado y el contexto de recolección de `valor` no están documentados en el CSV.
