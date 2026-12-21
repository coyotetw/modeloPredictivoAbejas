# Bitácora de decisiones

| Fecha | Fase | Decisión | Motivo |
|---|---|---|---|
| 2026-12-21 | — | Se rehace el trabajo desde cero con CRISP-DM, a partir de los 54 audios originales | Las etiquetas tienen errores y hace falta un proceso trazable |
| 2026-12-21 | 2 | Las 12 tomas fechadas en marzo de 2025 son del 21/09/2026; el apiario queda por identificar | El reloj del grabador estaba mal (lo informó Gonzalo); el apiario se dice en el audio |
| 2026-12-21 | 2 | Las correcciones se hacen solo con `scripts/corregir.py`, que anota cada cambio | Trazabilidad |
| 2026-12-21 | 2 | Las tomas de ManClyd y Chacra 230 (reloj: junio de 2025) son de diciembre de 2026, día a confirmar. La hora del grabador no se usa como dato | El reloj del grabador estaba mal (lo informó Gonzalo) |
| 2026-12-21 | 5 | Se suman 5 tomas del 21/12/2026 como conjunto de prueba, en `datos/originales/prueba/`, separadas de las de entrenamiento | Probar el modelo final una sola vez con datos que no vio |
| 2026-12-21 | 5 | Las 5 tomas de prueba se evalúan a ciegas: el estado lo conoce solo Gonzalo y se revela después de sellar las predicciones en un commit | Evitar ajustar el modelo a esas tomas |
