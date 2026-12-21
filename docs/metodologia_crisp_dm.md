# Metodología: CRISP-DM

CRISP-DM (*Cross-Industry Standard Process for Data Mining*) organiza un proyecto de datos en seis fases. No es una línea recta: de la evaluación se puede volver a los datos o al negocio.

```
Negocio ⇄ Datos → Preparación ⇄ Modelado → Evaluación → Despliegue
   ↑__________________________________________|
```

## 1. Comprensión del negocio
- Problema: para saber si una colmena perdió la reina hay que abrirla, lo que lleva tiempo y estresa a la colonia.
- Objetivo de negocio: indicarle al apicultor qué colmenas revisar primero.
- Objetivo de datos: ordenar las colmenas por un puntaje de orfandad a partir de 60 s de sonido en la piquera.
- Criterio de éxito: medirlo con colmenas que el modelo no escuchó (pendiente de definir el valor mínimo).

## 2. Comprensión de los datos
- Inventario de los 54 audios: duración, canales, nivel y etiqueta.
- Revisión de etiquetas: cada caso dudoso se anota y se confirma con el apicultor.
- Escucha y espectrogramas: voz, golpes, viento.

## 3. Preparación de los datos
- Detección y eliminación de voz y golpes en toda la grabación.
- Cálculo de características (bandas de frecuencia, MFCC, planitud, modulación).
- Decisión documentada sobre cómo tratar el desbalance (pesos, aumentación).

## 4. Modelado
- Empezar por el modelo más simple que se pueda explicar (regresión logística) y comparar contra otros.

## 5. Evaluación
- Siempre dejando afuera colmenas enteras (una colmena afuera), nunca segmentos al azar.
- Métricas: AUROC, detecciones y falsas alarmas al umbral elegido, intervalo de confianza.

## 6. Despliegue
- App y web, con el aviso de sus límites.

## Bitácora
Cada decisión se anota con fecha en `docs/bitacora.md`.
