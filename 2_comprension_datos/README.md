# Fase 2: Comprensión de los datos

## Inventario de los audios (`inventario_audios.csv`)

Se genera con `python scripts/inventario.py`, sin modificar los originales.

| Dato | Valor |
|---|---|
| Archivos | 54 WAV, 16 kHz, 16 bits |
| Duración total | 56,9 minutos |
| Duración por toma | de 27,5 s a 105,9 s (mediana 62 s) |
| Por estado | 50 con reina, 4 sin reina |
| Por apiario | Chacra230: 19 (3 sin reina) · ManClyd: 23 (0) · «Marzo»: 12 (1) |

## Hallazgos

1. **Los dos canales son idénticos** (correlación 1,0 en los 54 archivos): el grabador guarda mono duplicado en estéreo. Se puede trabajar con un solo canal sin perder nada.
2. **Todos los audios llegan al máximo (0 dBFS) y tienen recorte**: entre 0,13 % y 2,07 % de las muestras están saturadas. Lo más probable es la ganancia automática del grabador. Hay que decidir si afecta a las características (fase 3).
3. **Dos tomas cortas**: ManClyd C20 (27,5 s, con reina) y «Marzo» C10 (29,1 s, **sin reina**). En la versión anterior se duplicaron para llegar a 60 s; acá no se duplican.
4. **El desbalance es fuerte**: 4 sin reina contra 50 con reina, y ManClyd no tiene ninguna sin reina.

## Revisión de etiquetas (`datos/etiquetas/etiquetas_corregidas.csv`)

Ninguna etiqueta se cambió todavía. Hay 14 filas marcadas para revisar:

| Archivo | Colmena | Motivo | Confianza |
|---|---|---|---|
| 17062025192518.WAV | Chacra230 C09, sin reina | Sin nombre de colmena: asignada por la hora; la nota cita otro archivo (…192519) | baja |
| 17062025191220.WAV | Chacra230 C03, sin reina | Se llamaba «Colmena 3 - duda»; confirmada después por el apicultor | media |
| 12 archivos de marzo | «Marzo» C01 a C10 | «Marzo» es el mes, no el apiario; C01 y C03 se grabaron dos veces | alta (etiqueta) |

Preguntas para el apicultor:
- ¿La toma de las 19:25:18 del 17/06 es de la colmena 9 de Chacra 230?
- ¿Cómo y cuándo se confirmó que la colmena 3 de Chacra 230 estaba sin reina?
- ¿En qué apiario se grabaron las tomas de marzo? ¿Son las mismas colmenas que alguno de los otros dos?
- ¿Se sabe el subtipo de las sin reina (reciente, con celdas reales, obreras ponedoras)?
