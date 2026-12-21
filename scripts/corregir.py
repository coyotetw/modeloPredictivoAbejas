"""Corrige un campo de etiquetas_corregidas.csv y anota el cambio en registro_cambios.csv.

Uso:
    python scripts/corregir.py CAMPO "VALOR NUEVO" "MOTIVO" "CONFIRMADO POR" ARCHIVO [ARCHIVO ...]
"""
import csv, sys
from datetime import date
from pathlib import Path

E = Path(__file__).resolve().parent.parent / "datos" / "etiquetas"
campo, nuevo, motivo, quien, *archivos = sys.argv[1:]
ruta = E / "etiquetas_corregidas.csv"
filas = list(csv.DictReader(open(ruta, encoding="utf-8")))
cols = list(filas[0])
if campo not in cols:
    sys.exit(f"El campo {campo!r} no existe. Campos: {cols}")
faltan = set(archivos) - {r["archivo"] for r in filas}
if faltan:
    sys.exit(f"Archivos que no están en la planilla: {sorted(faltan)}")
cambios = []
for r in filas:
    if r["archivo"] in archivos and r[campo] != nuevo:
        cambios.append([date.today().isoformat(), r["archivo"], campo, r[campo], nuevo, motivo, quien])
        r[campo] = nuevo
with open(ruta, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader(); w.writerows(filas)
with open(E / "registro_cambios.csv", "a", newline="", encoding="utf-8") as f:
    csv.writer(f).writerows(cambios)
print(f"{len(cambios)} cambios en {campo!r}")
