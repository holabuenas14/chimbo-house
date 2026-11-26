"""Limpia los nombres y tipos sin modificar ni descartar observaciones."""

from pathlib import Path

import pandas as pd


RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
RUTA_ENTRADA = RAIZ_PROYECTO / "datos" / "crudo" / "encuesta.csv"
RUTA_SALIDA = RAIZ_PROYECTO / "datos" / "limpio" / "encuesta_limpia.csv"
RUTA_DOCUMENTACION = RAIZ_PROYECTO / "docs" / "limpieza.md"


def main():
    datos = pd.read_csv(
        RUTA_ENTRADA,
        sep=";",
        decimal=",",
        encoding="utf-8-sig",
    )
    columnas_esperadas = ["Años__ESTANDAR", "Value (Datos)"]
    if datos.columns.tolist() != columnas_esperadas:
        raise ValueError(
            "Las columnas del archivo no coinciden con las esperadas: "
            f"{datos.columns.tolist()}"
        )

    filas_originales = len(datos)
    vacios_por_columna = datos.isna().sum()
    duplicados = int(datos.duplicated().sum())

    datos = datos.rename(
        columns={
            "Años__ESTANDAR": "anio",
            "Value (Datos)": "valor",
        }
    )
    anios = pd.to_numeric(datos["anio"], errors="raise")
    if anios.notna().any() and not (anios.dropna() % 1 == 0).all():
        raise ValueError("La variable temporal contiene años que no son enteros.")
    datos["anio"] = anios.astype("Int64")
    datos["valor"] = pd.to_numeric(datos["valor"], errors="raise")

    RUTA_SALIDA.parent.mkdir(parents=True, exist_ok=True)
    datos.to_csv(RUTA_SALIDA, index=False, encoding="utf-8")

    documentacion = f"""# Limpieza de los datos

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

- Filas de entrada y salida: {filas_originales}.
- Filas duplicadas detectadas en la entrada: {duplicados}; no se eliminaron.
- Valores vacíos en la entrada: {int(vacios_por_columna.sum())}; no se imputaron.
- Columnas de entrada: `Años__ESTANDAR`, `Value (Datos)`.
- Columnas de salida: `anio`, `valor`.

La unidad, el significado y el contexto de recolección de `valor` no están documentados en el CSV.
"""
    RUTA_DOCUMENTACION.write_text(documentacion, encoding="utf-8")
    print(f"Archivo limpio generado: {RUTA_SALIDA.relative_to(RAIZ_PROYECTO)}")
    print(f"Documentación generada: {RUTA_DOCUMENTACION.relative_to(RAIZ_PROYECTO)}")
    print(f"Filas conservadas: {len(datos)} de {filas_originales}")


if __name__ == "__main__":
    main()
