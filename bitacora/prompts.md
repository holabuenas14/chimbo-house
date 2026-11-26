# Bitácora de prompts y decisiones

## Solicitud inicial

Se solicitó desarrollar por etapas un proyecto reproducible de análisis de datos en Python, con inventario, análisis temporal y gráficos Altair, documentación y preparación para GitHub Pages. La primera etapa comprende inspeccionar el dataset, preparar la estructura y configuración, y documentar el alcance analítico.

## Tareas realizadas

- Inspeccionado el archivo disponible `Hoja 3_data.csv`.
- Confirmado con Python y el módulo CSV que el archivo usa `;` y coma decimal.
- Copiado sin transformación a `datos/crudo/encuesta.csv`.
- Preparados los directorios, dependencias, reglas del proyecto y scripts de carga e inventario.
- Registrado el alcance analítico preliminar.

## Resultados de la inspección

- 65 registros y 2 variables: `Años__ESTANDAR` y `Value (Datos)`.
- Años entre 1961 y 2025, con 65 años distintos y sin años faltantes dentro del intervalo.
- 0 celdas vacías y 0 filas duplicadas.
- Valor mínimo: -0,897 (1976); máximo: 5,119 (2024); promedio: 1,541738.
- No se identificó en el archivo la unidad, significado, fuente ni contexto de recolección de la variable numérica.
- El plan de limpieza fue aprobado expresamente antes de ejecutarla.
- La limpieza conservó 65 filas y renombró las columnas a `anio` y `valor`.
- Los gráficos de distribución y cambio temporal se generaron con Altair; las tablas exactas y las lecturas se generaron con los scripts numerados.
- Se creó `docs/index.html` con gráficos integrados y diseño adaptable. En la entrega inicial no se activó Pages ni se hicieron cambios remotos; la publicación posterior tras autorización se registra al final de esta bitácora.
- La persona solicitante confirmó el nombre oficial del proyecto: “Proyecto Papoi”. No indicó autor, significado/unidad/fuente de `Value (Datos)` ni metodología de recolección; esos marcadores permanecen pendientes.

## Errores y correcciones

- pandas, Altair y NumPy no estaban instalados en el entorno inicial. Se declararon en `requirements.txt`, se instalaron y se usaron en los scripts.
- El nombre del archivo presente es `Hoja 3_data.csv`, mientras que la solicitud mencionó `Hoja 3_data(1).csv`. La copia se realizó desde el único archivo encontrado y su estructura coincide con la descrita.
- En la primera comprobación de formato, `git diff --check` encontró espacios finales en `README.md`; se quitaron y la comprobación posterior pasó.
- Una primera verificación automatizada comparó por posición el CSV limpio (orden original) con la línea (orden cronológico) y falló por ese supuesto de orden. Se corrigió la comprobación para comparar por año; los 65 pares coinciden exactamente.
- La validación HTML local confirmó idioma, viewport, enlaces, anclas, especificaciones Altair y respuestas HTTP 200 para la página, ambos gráficos y las lecturas. No hay un navegador instalado en el entorno para ejecutar una comprobación visual o de consola del navegador.

## Decisiones pendientes de aprobación o validación

- Validar personalmente el significado, unidad, fuente y contexto de recolección de `Value (Datos)`.
- Proporcionar el nombre del autor y cualquier información de metodología de recolección que se quiera publicar.
- Indicar el autor y completar el enlace de GitHub Pages cuando el sitio quede activo.
- Confirmar la comparabilidad metodológica de los registros entre años antes de interpretar el cambio temporal sustantivamente.

## Publicación remota

- Con autorización expresa, se publicó el proyecto en `main` mediante el commit `8bcaada`.
- La creación de GitHub Pages desde `main` y `/docs` respondió `403 Resource not accessible by integration`; la consulta posterior no encontró un sitio configurado (`404`).
- La URL esperada `https://holabuenas14.github.io/chimbo-house/` todavía responde `404`. La página está en el repositorio, pero falta activar Pages desde **Settings → Pages** con la rama `main` y la carpeta `/docs`.
