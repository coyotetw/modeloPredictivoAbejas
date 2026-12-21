# Fase 2: Comprensión de los datos

## Inventario de los audios (`inventario_audios.csv`)

Se genera con `python scripts/inventario.py`, sin modificar los originales.

| Dato | Valor |
|---|---|
| Archivos | 54 WAV, 16 kHz, 16 bits |
| Duración total | 56,9 minutos |
| Duración por toma | de 27,5 s a 105,9 s (mediana 62 s) |
| Por estado | 50 con reina, 4 sin reina |
| Por apiario | Chacra230: 19 (3 sin reina) · ManClyd: 23 (0) · por identificar: 12 (1) |

## Hallazgos

0. **El reloj del grabador está mal**: marcó marzo y junio de 2025 para tomas del 21/09/2026 y de diciembre de 2026. Las fechas reales están en `fecha_real`; del reloj solo se usa el orden de las tomas dentro de cada día.

1. **Los dos canales son idénticos** (correlación 1,0 en los 54 archivos): el grabador guarda mono duplicado en estéreo. Se puede trabajar con un solo canal sin perder nada.
2. **Todos los audios llegan al máximo (0 dBFS) y tienen recorte**: entre 0,13 % y 2,07 % de las muestras están saturadas. Lo más probable es la ganancia automática del grabador. Hay que decidir si afecta a las características (fase 3).
3. **Dos tomas cortas**: ManClyd C20 (27,5 s, con reina) y C10 del 21/09 (apiario por identificar) (29,1 s, **sin reina**). En la versión anterior se duplicaron para llegar a 60 s; acá no se duplican.
4. **El desbalance es fuerte**: 4 sin reina contra 50 con reina, y ManClyd no tiene ninguna sin reina.

## Revisión de etiquetas (`datos/etiquetas/etiquetas_corregidas.csv`)

Ninguna etiqueta se cambió todavía. Hay 14 filas marcadas para revisar:

| Archivo | Colmena | Motivo | Confianza |
|---|---|---|---|
| 17062025192518.WAV | Chacra230 C09, sin reina | Sin nombre de colmena: asignada por la hora; la nota cita otro archivo (…192519) | baja |
| 17062025191220.WAV | Chacra230 C03, sin reina | Se llamaba «Colmena 3 - duda»; confirmada después por el apicultor | media |
| 12 archivos fechados «18/03/2025» y «19/03/2025» | C01 a C10 | El reloj del grabador estaba mal: son del **21/09/2026** (corregido). Falta el apiario, que se dice en el audio. C01 y C03 se grabaron dos veces | alta (etiqueta) |

Preguntas para el apicultor:
- ¿La toma de las 19:25:18 del 17/06 es de la colmena 9 de Chacra 230?
- ¿Cómo y cuándo se confirmó que la colmena 3 de Chacra 230 estaba sin reina?
- ¿Las 12 tomas del 21/09 fueron todas ese día? ¿Son las mismas colmenas que alguno de los otros dos apiarios?
- ¿Qué días exactos de diciembre de 2026 se grabaron ManClyd y Chacra 230? ¿La hora del grabador es correcta?
- ¿Se sabe el subtipo de las sin reina (reciente, con celdas reales, obreras ponedoras)?

## Correcciones aplicadas

Cada cambio está en `datos/etiquetas/registro_cambios.csv` y se hace con `python scripts/corregir.py`.

| Fecha | Qué | Archivos |
|---|---|---|
| 2026-12-21 | Fecha real 21/09/2026 (el reloj del grabador marcaba marzo de 2025) y apiario «Marzo» → por identificar | Los 12 fechados en marzo |
| 2026-12-21 | Fecha real diciembre de 2026, día a confirmar (el reloj marcaba junio de 2025). Fecha y hora del grabador marcadas como no confiables en las 54 tomas | Los 42 de ManClyd y Chacra 230 |

## Conjunto de prueba del 21/12/2026 (`datos/originales/prueba/`)

5 tomas grabadas el 21/12/2026 (el reloj del grabador marcaba 24/06/2025). **Se guardan aparte y no se usan ni para entrenar ni para elegir el modelo**: sirven para probar el modelo final una sola vez, con colmenas y un día que no vio.

| Archivo | Duración | Nivel | Recorte |
|---|---|---|---|
| 24062025195418.WAV | 36,0 s | −13,8 dBFS | 0,007 % |
| 24062025195603.WAV | 38,5 s | −25,2 dBFS | 0,004 % |
| 24062025200504.WAV | 54,8 s | −28,0 dBFS | 0,014 % |
| 24062025201321.WAV | 44,0 s | −20,3 dBFS | 0,032 % |
| 24062025201550.WAV | 47,4 s | −22,4 dBFS | 0,053 % |

- Tienen **mucho menos recorte** que las 54 anteriores (0,13 % a 2 %). Si cambió la ganancia del grabador, puede afectar las características: hay que tenerlo en cuenta al evaluar.
- Son más cortas que 60 s.
- Solo se sabe que son del Valle. El estado está **oculto a propósito**: es una prueba a ciegas (ver `5_evaluacion/prueba_a_ciegas.md`).
