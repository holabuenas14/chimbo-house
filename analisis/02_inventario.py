"""Genera un inventario descriptivo de las variables del archivo crudo."""

from pathlib import Path

import pandas as pd


RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
RUTA_DATOS = RAIZ_PROYECTO / "datos" / "crudo" / "encuesta.csv"
RUTA_SALIDA = RAIZ_PROYECTO / "docs" / "inventario.md"

TIPOS_CONCEPTUALES = {
    "Años__ESTANDAR": "Temporal (año)",
    "Value (Datos)": "Numérica",
}


def main():
    datos = pd.read_csv(
        RUTA_DATOS,
        sep=";",
        decimal=",",
        encoding="utf-8-sig",
    )

    filas = []
    for nombre in datos.columns:
        valores_validos = datos[nombre].dropna()
        tipo = TIPOS_CONCEPTUALES.get(nombre, "Por clasificar")
        ejemplos = ", ".join(str(valor) for valor in valores_validos.head(3))
        filas.append(
            "| {nombre} | {tipo} | {validos} | {vacios} | {distintos} | {ejemplos} |".format(
                nombre=nombre,
                tipo=tipo,
                validos=int(datos[nombre].notna().sum()),
                vacios=int(datos[nombre].isna().sum()),
                distintos=int(datos[nombre].nunique(dropna=True)),
                ejemplos=ejemplos or "—",
            )
        )

    RUTA_SALIDA.parent.mkdir(parents=True, exist_ok=True)
    contenido = [
        "# Inventario del dataset",
        "",
        "Archivo analizado: `datos/crudo/encuesta.csv`.",
        f"Dimensiones: {len(datos)} registros y {len(datos.columns)} variables.",
        "",
        "| Variable | Tipo conceptual | Valores válidos | Valores vacíos | Valores distintos | Tres ejemplos |",
        "|---|---|---:|---:|---:|---|",
        *filas,
        "",
        "La variable `Años__ESTANDAR` se clasifica como temporal (año), no como categoría nominal. "
        "La unidad, el significado y el contexto de `Value (Datos)` no están indicados en el CSV.",
        "",
    ]
    RUTA_SALIDA.write_text("\n".join(contenido), encoding="utf-8")
    print(f"Inventario generado en: {RUTA_SALIDA.relative_to(RAIZ_PROYECTO)}")


if __name__ == "__main__":
    main()
