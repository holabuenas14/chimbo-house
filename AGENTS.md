# Reglas del proyecto

- Toda la comunicación y los comentarios del código deben estar en español.
- Nunca modificar ni eliminar archivos de `datos/crudo/`.
- No inventar, completar ni estimar datos.
- Todos los cálculos deben realizarse mediante scripts de Python numerados en `analisis/`.
- Los scripts deben poder ejecutarse nuevamente sin errores.
- Los gráficos deben realizarse con Altair y guardarse como HTML en `docs/graficos/`.
- Cada gráfico debe incluir título, ejes legibles, tamaño de muestra y fuente de los datos.
- Antes de realizar una modificación importante, presentar el plan y esperar aprobación.
- Al finalizar cada tarea, informar qué archivos se crearon o modificaron.
- Mantener en `bitacora/prompts.md` los prompts utilizados y las decisiones tomadas.
- No realizar la limpieza hasta recibir aprobación expresa del plan de limpieza.

## Alcance del proyecto analítico

El archivo disponible contiene una variable temporal (`Años__ESTANDAR`) y una variable numérica (`Value (Datos)`):

- **A. Distribución: sí.** Se puede describir la distribución de los 65 valores numéricos observados.
- **B. Ranking: sí, con alcance descriptivo.** Se pueden ordenar los años observados según su valor, sin inferir por qué difieren. No es uno de los análisis centrales previstos.
- **C. Relación: no como análisis entre variables explicativas independientes.** Solo hay una medida y un año; el vínculo entre ambos se aborda como cambio en el tiempo.
- **D. Cambio en el tiempo: sí.** Los valores pueden representarse cronológicamente para los años presentes en el archivo. La inspección inicial encuentra registros para cada año de 1961 a 2025.
- **E. Espacial: no.** No hay variable geográfica.

El análisis no atribuirá unidad, significado, fuente ni contexto de recolección a `Value (Datos)` mientras esa información no sea proporcionada y validada.