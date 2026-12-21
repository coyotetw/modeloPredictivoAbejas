# Monitor de Abeja Reina: detección acústica de colmenas sin reina (CRISP-DM)

Trabajo Final de la Licenciatura en Ciencia de Datos (Universidad Gran Rosario). Rehecho desde cero a partir de los audios originales, siguiendo la metodología **CRISP-DM**.

## Estructura

| Carpeta | Fase CRISP-DM | Qué va |
|---|---|---|
| `1_comprension_negocio/` | 1. Comprensión del negocio | El problema del apicultor, los objetivos y el criterio de éxito |
| `2_comprension_datos/` | 2. Comprensión de los datos | Inventario, escucha, calidad y revisión de etiquetas |
| `3_preparacion_datos/` | 3. Preparación de los datos | Limpieza (voz y golpes), recortes y cálculo de características |
| `4_modelado/` | 4. Modelado | Modelos probados y sus parámetros |
| `5_evaluacion/` | 5. Evaluación | Evaluación con colmenas que el modelo no vio |
| `6_despliegue/` | 6. Despliegue | App y página web |
| `datos/originales/valle/` | — | Los 54 audios para entrenar y evaluar. **No se modifican nunca.** |
| `datos/originales/prueba/` | — | Tomas reservadas para la prueba final: no se usan para entrenar ni para elegir el modelo |
| `datos/etiquetas/` | — | Etiquetas originales, corregidas y el registro de cada cambio |
| `datos/derivados/` | — | Todo lo que se calcula a partir de los originales; se puede volver a generar |
| `scripts/` | — | Código reutilizable |
| `docs/` | — | Metodología y documentos de la tesis |

## Reglas de los datos

1. Los audios de `datos/originales/` no se editan, no se renombran y no se borran. `datos/originales/huellas_sha256.csv` permite comprobarlo con `python scripts/verificar_originales.py`.
2. `datos/etiquetas/etiquetas_originales.csv` es la planilla tal como estaba: tampoco se edita.
3. Las correcciones se hacen en `datos/etiquetas/etiquetas_corregidas.csv`, y cada una se anota en `datos/etiquetas/registro_cambios.csv` con el motivo y quién la confirmó.
4. Las variantes generadas (aumentación) no son colmenas nuevas y nunca se mezclan con los originales.

## Origen de los audios

Valle Inferior del Río Chubut (Gaiman), tres apiarios. Grabó Mirko Schivi con un grabador Ruffo RF-REC6 en la piquera: WAV de 16 kHz, estéreo, 16 bits. 54 archivos de entrenamiento y evaluación (21/09/2026 y diciembre de 2026) y 5 de prueba (21/12/2026). El reloj del grabador estaba mal: las fechas de los nombres de archivo no son las reales.
