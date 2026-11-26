"""Genera interpretaciones descriptivas y tablas con las cifras graficadas."""

from pathlib import Path

import pandas as pd


RAIZ_PROYECTO = Path(__file__).resolve().parents[1]
RUTA_DATOS = RAIZ_PROYECTO / "datos" / "limpio" / "encuesta_limpia.csv"
RUTA_DISTRIBUCION = RAIZ_PROYECTO / "docs" / "tablas" / "distribucion.csv"
RUTA_CAMBIO = RAIZ_PROYECTO / "docs" / "tablas" / "cambio_tiempo.csv"
RUTA_SALIDA = RAIZ_PROYECTO / "docs" / "lecturas.md"


def tabla_markdown(encabezados, filas):
    lineas = [
        "| " + " | ".join(encabezados) + " |",
        "|" + "|".join("---" for _ in encabezados) + "|",
    ]
    lineas.extend("| " + " | ".join(map(str, fila)) + " |" for fila in filas)
    return "\n".join(lineas)


def main():
    datos = pd.read_csv(RUTA_DATOS).sort_values("anio")
    frecuencias = pd.read_csv(RUTA_DISTRIBUCION)
    cambio = pd.read_csv(RUTA_CAMBIO).sort_values("anio")
    if datos.empty or frecuencias.empty or cambio.empty:
        raise ValueError("Faltan datos o tablas generadas por los scripts de análisis.")
    if datos[["anio", "valor"]].isna().any().any():
        raise ValueError("Hay valores vacíos; no se generará una interpretación incompleta.")

    variaciones = cambio.assign(cambio_anual=cambio["valor"].diff()).dropna(
        subset=["cambio_anual"]
    )
    minimo = datos.loc[datos["valor"].idxmin()]
    maximo = datos.loc[datos["valor"].idxmax()]
    mayor_aumento = variaciones.loc[variaciones["cambio_anual"].idxmax()]
    mayor_disminucion = variaciones.loc[variaciones["cambio_anual"].idxmin()]
    delta_extremos = float(cambio.iloc[-1]["valor"] - cambio.iloc[0]["valor"])
    negativos = int((datos["valor"] < 0).sum())
    positivos = int((datos["valor"] > 0).sum())

    filas_frecuencias = [
        (fila.intervalo, int(fila.frecuencia))
        for fila in frecuencias.itertuples(index=False)
    ]
    filas_tiempo = [
        (int(fila.anio), f"{fila.valor:.3f}")
        for fila in cambio.itertuples(index=False)
    ]

    contenido = f"""# Lecturas de los gráficos

## Gráfico 1: distribución

### Qué representa

El histograma resume la distribución de los {len(datos)} valores de `valor` mediante diez intervalos de igual anchura calculados sobre el rango observado.

### Patrones y valores importantes

Se observan {negativos} valores negativos y {positivos} positivos. El mínimo es {minimo['valor']:.3f} ({int(minimo['anio'])}) y el máximo es {maximo['valor']:.3f} ({int(maximo['anio'])}); la media es {datos['valor'].mean():.6f} y la mediana {datos['valor'].median():.3f}. Estas son descripciones de los registros disponibles, no explicaciones del fenómeno.

### Cifras exactas del histograma

La tabla muestra los intervalos usados y su frecuencia. Los 65 valores observados que alimentan ambos gráficos aparecen en la tabla cronológica del gráfico 2.

{tabla_markdown(["Intervalo", "Observaciones"], filas_frecuencias)}

### Limitaciones

La variable no tiene unidad ni significado documentados. El histograma describe únicamente estos registros; no demuestra que representen una población completa.

## Gráfico 2: cambio en el tiempo

### Qué representa

La serie muestra un registro por cada año disponible, ordenado cronológicamente, sin añadir ni interpolar observaciones.

### Patrones, aumentos y disminuciones

Entre {int(cambio.iloc[0]['anio'])} ({cambio.iloc[0]['valor']:.3f}) y {int(cambio.iloc[-1]['anio'])} ({cambio.iloc[-1]['valor']:.3f}), el cambio entre extremos es {delta_extremos:+.3f}. La evolución no es monotónica: hay fluctuaciones y disminuciones entre años. El mayor aumento interanual observado es {mayor_aumento['cambio_anual']:+.3f} hasta {int(mayor_aumento['anio'])}; la mayor disminución es {mayor_disminucion['cambio_anual']:+.3f} hasta {int(mayor_disminucion['anio'])}. El máximo global es {maximo['valor']:.3f} en {int(maximo['anio'])} y el mínimo global {minimo['valor']:.3f} en {int(minimo['anio'])}.

La diferencia entre los valores de inicio y final y las variaciones anuales son observaciones estadísticas; no identifican causas ni explican el significado de la serie.

### Cifras exactas representadas

Esta tabla contiene el año y el valor exactos usados para la línea. Los mismos valores, sin el eje temporal, son las observaciones que componen el histograma.

{tabla_markdown(["Año", "Valor"], filas_tiempo)}

### Limitaciones

El CSV no informa la unidad, definición, procedencia ni metodología de recolección de `valor`. No se realizan afirmaciones causales ni de representatividad poblacional. La fuente original y el contexto deben ser confirmados por la persona responsable del dataset.

## Hallazgos para validar

- Confirmar qué mide `Value (Datos)` y en qué unidad.
- Confirmar la fuente original y el método de recolección.
- Validar si los registros corresponden a una serie comparable a lo largo de todos los años.
- Confirmar que estos registros representan el universo de interés antes de generalizar los resultados.
"""
    RUTA_SALIDA.write_text(contenido, encoding="utf-8")
    print(f"Lecturas y tablas exactas generadas: {RUTA_SALIDA.relative_to(RAIZ_PROYECTO)}")
    print(
        f"Entre extremos: {delta_extremos:+.3f}; "
        f"mayor aumento: {mayor_aumento['cambio_anual']:+.3f} "
        f"hasta {int(mayor_aumento['anio'])}; "
        f"mayor disminución: {mayor_disminucion['cambio_anual']:+.3f} "
        f"hasta {int(mayor_disminucion['anio'])}."
    )


if __name__ == "__main__":
    main()
