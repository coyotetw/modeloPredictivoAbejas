# Prueba a ciegas (5 tomas del 21/12/2026)

## Por qué a ciegas
Quien arma y ajusta el modelo no conoce el estado de estas colmenas. Así no puede, ni sin querer, elegir umbrales, características o versiones que acierten justo en estas tomas. Es la forma más honesta de medir si el modelo sirve con colmenas nuevas.

## Lo que se sabe
- Son del Valle Inferior del Río Chubut. No se sabe el apiario ni la colmena.
- Se grabaron el 21/12/2026 con el mismo grabador (el reloj marcaba 24/06/2025).
- El estado (con o sin reina) lo conoce solo Gonzalo Cortez Riquelme, y **no se guarda en este repositorio** hasta el paso 4.

## Protocolo
1. **Congelar el modelo.** Se termina de entrenar y elegir el modelo solo con `datos/originales/valle/`. Se fija el umbral de alerta antes de mirar estas tomas.
2. **Predecir.** Se calcula el puntaje de orfandad de las 5 tomas con el modelo congelado y se guarda en `5_evaluacion/prueba_a_ciegas_predicciones.csv` (archivo, puntaje, alerta sí/no, versión del modelo).
3. **Sellar.** Se hace un commit con las predicciones. El número del commit prueba que se hicieron antes de conocer el estado.
4. **Revelar.** Recién entonces Gonzalo carga el estado en `datos/etiquetas/etiquetas_prueba.csv`, en otro commit.
5. **Comparar.** Se cuenta cuántas acierta, sin volver a ajustar nada. Si el modelo se cambia después, esa nueva versión ya no se puede medir con estas tomas.

## Límites
Con 5 tomas no se puede calcular un AUROC confiable: el resultado es una prueba de funcionamiento, no una medida de precisión. Además, estas tomas tienen mucho menos recorte que las de entrenamiento, así que una diferencia de puntaje puede deberse al grabador y no a la colmena.
