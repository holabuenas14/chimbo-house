"""Carga e inspección inicial del archivo crudo."""

from pathlib import Path

import pandas as pd


RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
RUTA_DATOS = RAIZ_PROYECTO / "datos" / "crudo" / "encuesta.csv"


def main():
    datos = pd.read_csv(
        RUTA_DATOS,
        sep=";",
        decimal=",",
        encoding="utf-8-sig",
    )

    print(f"Filas: {datos.shape[0]}")
    print(f"Columnas: {datos.shape[1]}")
    print(f"Nombres exactos de las variables: {datos.columns.tolist()}")
    print("\nPrimeras cinco filas:")
    print(datos.head().to_string(index=False))
    print("\nValores vacíos por variable:")
    print(datos.isna().sum().to_string())
    print(f"\nRegistros duplicados: {datos.duplicated().sum()}")
    print("\nTipos de datos:")
    print(datos.dtypes.to_string())

    variable_valor = "Value (Datos)"
    if variable_valor not in datos.columns:
        raise ValueError(f"No se encontró la columna esperada: {variable_valor}")

    print(f"\nEstadísticas descriptivas de {variable_valor}:")
    print(datos[variable_valor].describe().to_string())

    variable_anio = "Años__ESTANDAR"
    if variable_anio not in datos.columns:
        raise ValueError(f"No se encontró la columna esperada: {variable_anio}")

    anios = pd.to_numeric(datos[variable_anio], errors="coerce")
    anios_validos = anios.dropna()
    son_enteros = (anios_validos % 1 == 0).all()
    print("\nVerificación de años:")
    print(f"Años interpretables como números: {anios.notna().sum()} de {len(datos)}")
    print(f"Todos los años válidos son enteros: {son_enteros}")
    if not anios_validos.empty:
        print(f"Rango observado: {int(anios_validos.min())}–{int(anios_validos.max())}")


if __name__ == "__main__":
    main()
