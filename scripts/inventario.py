"""Fase 2 (comprensión de los datos): inventario de los audios originales.

Lee cada WAV sin modificarlo y guarda en 2_comprension_datos/inventario_audios.csv
su formato, duración, nivel, recorte y la diferencia entre los dos canales.
"""
import csv
from pathlib import Path
import numpy as np
import soundfile as sf

RAIZ = Path(__file__).resolve().parent.parent
ETIQ = {}
for n in ("etiquetas_corregidas.csv", "etiquetas_prueba.csv"):
    ETIQ.update({r["archivo"]: r for r in csv.DictReader(open(RAIZ / "datos/etiquetas" / n, encoding="utf-8"))})
filas = []
for p in sorted((RAIZ / "datos/originales").glob("*/*.WAV")):
    x, sr = sf.read(p, always_2d=True)
    mono = x.mean(axis=1)
    rms = np.sqrt(np.mean(mono ** 2))
    corr = float(np.corrcoef(x[:, 0], x[:, 1])[0, 1]) if x.shape[1] == 2 else 1.0
    e = ETIQ.get(p.name, {})
    filas.append({
        "conjunto": p.parent.name, "archivo": p.name, "apiario": e.get("apiario", ""), "colmena": e.get("colmena", ""), "estado": e.get("estado", ""),
        "frecuencia_muestreo_hz": sr, "canales": x.shape[1], "duracion_s": round(len(x) / sr, 2),
        "nivel_dbfs": round(20 * np.log10(rms + 1e-12), 1), "pico_dbfs": round(20 * np.log10(np.abs(x).max() + 1e-12), 1),
        "recorte_pct": round(100 * np.mean(np.abs(x) >= 0.999), 3),
        "correlacion_canales": round(corr, 4),
    })
out = RAIZ / "2_comprension_datos" / "inventario_audios.csv"
with open(out, "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=list(filas[0]))
    w.writeheader(); w.writerows(filas)
print(f"{len(filas)} audios -> {out.relative_to(RAIZ)}")
