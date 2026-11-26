"""Ordena cronológicamente y grafica los valores disponibles por año."""

from pathlib import Path

import altair as alt
import pandas as pd


RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
RUTA_DATOS = RAIZ_PROYECTO / "datos" / "limpio" / "encuesta_limpia.csv"
RUTA_GRAFICO = RAIZ_PROYECTO / "docs" / "graficos" / "cambio_tiempo.html"
RUTA_TABLA = RAIZ_PROYECTO / "docs" / "tablas" / "cambio_tiempo.csv"
FUENTE = "Archivo proporcionado: Hoja 3_data.csv; procedencia original pendiente"


def main():
    datos = pd.read_csv(RUTA_DATOS).sort_values("anio")
    if datos[["anio", "valor"]].isna().any().any():
        raise ValueError("Hay años o valores vacíos; revisar el dataset antes de graficar.")
    if datos.empty:
        raise ValueError("No hay pares de año y valor disponibles para graficar.")
    if datos["anio"].duplicated().any():
        raise ValueError("Hay más de un registro para algún año; revisar antes de graficar.")

    RUTA_GRAFICO.parent.mkdir(parents=True, exist_ok=True)
    RUTA_TABLA.parent.mkdir(parents=True, exist_ok=True)
    datos.to_csv(RUTA_TABLA, index=False, encoding="utf-8")

    titulo = alt.TitleParams(
        text="Cambio de los valores a través del tiempo",
        subtitle=[
            f"Un registro por cada año disponible (n = {len(datos)})",
            f"Fuente: {FUENTE}",
        ],
        anchor="start",
    )
    grafico = (
        alt.Chart(datos)
        .mark_line(
            color="#16827a",
            strokeWidth=2.5,
            point=alt.OverlayMarkDef(color="#0f5e59", filled=True, size=45),
        )
        .encode(
            x=alt.X(
                "anio:Q",
                title="Año",
                axis=alt.Axis(format="d", tickCount=13, labelAngle=0),
            ),
            y=alt.Y("valor:Q", title="Valor (unidad no especificada)"),
            order=alt.Order("anio:Q", sort="ascending"),
            tooltip=[
                alt.Tooltip("anio:Q", title="Año", format="d"),
                alt.Tooltip("valor:Q", title="Valor", format=".3f"),
            ],
        )
        .properties(width="container", height=380, title=titulo)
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

    cambio = float(datos.iloc[-1]["valor"] - datos.iloc[0]["valor"])
    variaciones = datos.assign(cambio_anual=datos["valor"].diff()).dropna(
        subset=["cambio_anual"]
    )
    mayor_aumento = variaciones.loc[variaciones["cambio_anual"].idxmax()]
    mayor_disminucion = variaciones.loc[variaciones["cambio_anual"].idxmin()]
    fila_minima = datos.loc[datos["valor"].idxmin()]
    fila_maxima = datos.loc[datos["valor"].idxmax()]
    print(f"Observaciones graficadas: {len(datos)}")
    print(
        f"Rango de años: {int(datos['anio'].min())}–{int(datos['anio'].max())}; "
        f"cambio entre extremos: {cambio:.3f}"
    )
    print(
        f"Mínimo: {fila_minima['valor']:.3f} ({int(fila_minima['anio'])}); "
        f"máximo: {fila_maxima['valor']:.3f} ({int(fila_maxima['anio'])})"
    )
    print(
        "Mayor aumento interanual: "
        f"{mayor_aumento['cambio_anual']:.3f} hasta {int(mayor_aumento['anio'])}"
    )
    print(
        "Mayor disminución interanual: "
        f"{mayor_disminucion['cambio_anual']:.3f} hasta {int(mayor_disminucion['anio'])}"
    )
    print(f"Gráfico generado: {RUTA_GRAFICO.relative_to(RAIZ_PROYECTO)}")
    print(f"Tabla exacta: {RUTA_TABLA.relative_to(RAIZ_PROYECTO)}")
    print(datos.to_string(index=False))


if __name__ == "__main__":
    main()
