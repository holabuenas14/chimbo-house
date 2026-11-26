"""Resume y grafica la distribución de los valores observados."""

from pathlib import Path

import altair as alt
import numpy as np
import pandas as pd


RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
RUTA_DATOS = RAIZ_PROYECTO / "datos" / "limpio" / "encuesta_limpia.csv"
RUTA_GRAFICO = RAIZ_PROYECTO / "docs" / "graficos" / "distribucion.html"
RUTA_TABLA = RAIZ_PROYECTO / "docs" / "tablas" / "distribucion.csv"
FUENTE = "Archivo proporcionado: Hoja 3_data.csv; procedencia original pendiente"


def main():
    datos = pd.read_csv(RUTA_DATOS)
    if datos["valor"].isna().any():
        raise ValueError("Hay valores vacíos; revisar el dataset antes de graficar.")
    valores = datos["valor"].to_numpy(dtype=float)
    if valores.size == 0:
        raise ValueError("No hay valores numéricos disponibles para graficar.")

    frecuencias, limites = np.histogram(valores, bins=10)
    tabla = pd.DataFrame(
        {
            "inicio": limites[:-1],
            "fin": limites[1:],
            "frecuencia": frecuencias,
        }
    )
    tabla["intervalo"] = [
        f"[{inicio:.4f}, {fin:.4f}{']' if indice == len(frecuencias) - 1 else ')'}"
        for indice, (inicio, fin) in enumerate(zip(limites[:-1], limites[1:]))
    ]

    RUTA_GRAFICO.parent.mkdir(parents=True, exist_ok=True)
    RUTA_TABLA.parent.mkdir(parents=True, exist_ok=True)
    tabla.to_csv(RUTA_TABLA, index=False, encoding="utf-8")

    titulo = alt.TitleParams(
        text="Distribución de los valores observados",
        subtitle=[
            f"Histograma de {len(valores)} observaciones (n = {len(valores)})",
            f"Fuente: {FUENTE}",
        ],
        anchor="start",
    )
    grafico = (
        alt.Chart(tabla)
        .mark_bar(color="#2563a6", stroke="#183b5b", strokeWidth=1)
        .encode(
            x=alt.X(
                "inicio:Q",
                title="Valor (unidad no especificada)",
                axis=alt.Axis(format=".1f", tickCount=8),
            ),
            x2=alt.X2("fin:Q"),
            y=alt.Y("frecuencia:Q", title="Cantidad de observaciones"),
            tooltip=[
                alt.Tooltip("intervalo:N", title="Intervalo"),
                alt.Tooltip("frecuencia:Q", title="Observaciones", format="d"),
            ],
        )
        .properties(width="container", height=350, title=titulo)
        .configure(background="#ffffff")
        .configure_view(stroke=None)
        .configure_axis(
            labelColor="#405268",
            titleColor="#1c2b3a",
            gridColor="#e9eef3",
            domainColor="#a8b5c3",
        )
        .configure_title(color="#12283d", fontSize=20, subtitleColor="#52677a")
    )
    grafico.save(str(RUTA_GRAFICO), embed_options={"actions": False})

    print(f"Observaciones graficadas: {len(valores)}")
    print(f"Media: {valores.mean():.6f}; mediana: {np.median(valores):.3f}")
    print(f"Valores negativos: {int((valores < 0).sum())}; positivos: {int((valores > 0).sum())}")
    print(f"Mínimo: {valores.min():.3f}; máximo: {valores.max():.3f}")
    print(f"Histograma generado: {RUTA_GRAFICO.relative_to(RAIZ_PROYECTO)}")
    print(f"Tabla de frecuencias: {RUTA_TABLA.relative_to(RAIZ_PROYECTO)}")
    print(tabla[["intervalo", "frecuencia"]].to_string(index=False))


if __name__ == "__main__":
    main()
