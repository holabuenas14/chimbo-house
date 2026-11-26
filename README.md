# Proyecto Papoi

> **Nombre original del proyecto:** Proyecto Papoi.
> **Autor:** pendiente de indicar.

## Introducción

Este repositorio organiza la exploración de un archivo con valores asociados a años entre 1961 y 2025. En esta primera etapa se verificó la estructura del CSV y se prepararon scripts reproducibles de carga e inventario.

## ¿Cuál es el análisis de datos?

El análisis de datos consiste en revisar, organizar y resumir datos para describir sus características y comunicar patrones observables. En este proyecto, los cálculos se documentan y se realizan con scripts de Python.

## Objetivo general

Describir la distribución de los valores registrados y examinar su cambio a través del tiempo, sin atribuirles un significado que no esté documentado.

## Descripción del dataset

- **Archivo de origen disponible:** `Hoja 3_data.csv`.
- **Copia de trabajo inalterada:** `datos/crudo/encuesta.csv`.
- **Formato:** CSV separado por punto y coma (`;`), con coma decimal.
- **Tamaño verificado:** 65 registros y 2 variables.
- **Periodo:** 1961–2025; se observan los 65 años del intervalo.
- **Fuente y contexto de recolección:** pendientes de confirmar.

## Variables utilizadas

| Variable original | Clasificación | Descripción disponible |
|---|---|---|
| `Años__ESTANDAR` | Temporal (año) | Año al que corresponde el registro. |
| `Value (Datos)` | Numérica | El archivo no indica unidad ni significado. |

## Metodología

La lectura del archivo respeta su separador `;` y su decimal con coma. El script `analisis/01_carga.py` imprime la estructura, faltantes, duplicados, tipos, estadísticas y verificación de años. `analisis/02_inventario.py` genera `docs/inventario.md`.

La limpieza aún no se ha ejecutado y requiere aprobación del plan antes de continuar. No se modificarán los datos originales de `datos/crudo/`.

## Alcance analítico

- **Distribución:** viable para describir los 65 valores numéricos.
- **Ranking:** posible como ordenamiento descriptivo de los años por valor, pero no es un análisis central previsto.
- **Relación:** no se propone como análisis entre variables explicativas independientes; la relación del valor con el año se trata como cambio temporal.
- **Cambio en el tiempo:** viable con los registros observados, ordenados cronológicamente.
- **Espacial:** no viable; no hay variables geográficas.

## Herramientas utilizadas

Python, pandas, NumPy y Altair están declarados en `requirements.txt`. La instalación y generación de gráficos se completarán en las siguientes etapas.

## Principales resultados

- No se observaron celdas vacías ni filas duplicadas.
- El valor mínimo observado es **−0,897** (1976) y el máximo **5,119** (2024).
- El promedio aritmético observado es **1,541738**.
- La mediana es **1,359**; se encontraron 12 valores negativos y 53 positivos.
- Entre 1961 y 2025, el cambio entre valores extremos es **+4,169**, con fluctuaciones interanuales.
- La mayor subida interanual fue **+1,853** hasta 2023; la mayor bajada, **−1,294** hasta 2021.
- Estos son resúmenes descriptivos de los datos disponibles; no permiten inferir el significado de la variable ni representar una población completa.

## Limitaciones

El CSV no proporciona la unidad, definición, fuente, metodología de recolección ni población de referencia de `Value (Datos)`. Esos elementos deben ser confirmados antes de redactar explicaciones contextuales. Los resultados no constituyen por sí mismos evidencia de causalidad o representatividad.

## Enlace a la página publicada

La página está en [`docs/index.html`](docs/index.html). Enlace público: pendiente de activar GitHub Pages.

Para publicarla:

1. Abre **Settings → Pages** en el repositorio de GitHub.
2. En **Build and deployment**, selecciona **Deploy from a branch**.
3. Elige la rama `main` y la carpeta `/docs`, y guarda.
4. Espera a que termine el despliegue. GitHub mostrará la URL pública en esa misma sección.
5. Abre la URL en una ventana privada o sin sesión iniciada para comprobar que la página y los gráficos cargan públicamente.

No se ha publicado ni se han realizado cambios remotos.

## Reproducibilidad

Instala las dependencias con `python -m pip install -r requirements.txt` y ejecuta desde la raíz:

```bash
python analisis/01_carga.py
python analisis/02_inventario.py
python analisis/03_limpieza.py
python analisis/04_distribucion.py
python analisis/05_cambio_tiempo.py
python analisis/06_lecturas.py
```

El orden importa: ejecutar primero limpieza, luego los dos análisis/gráficos y al final las lecturas. Los scripts generan `docs/inventario.md`, `docs/limpieza.md`, los gráficos HTML, tablas CSV y `docs/lecturas.md`.
