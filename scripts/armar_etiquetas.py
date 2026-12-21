"""Arma la primera versión de etiquetas_corregidas.csv a partir de etiquetas_originales.csv.

No cambia ninguna etiqueta: solo ordena las columnas y marca los casos a revisar.
Las correcciones posteriores se hacen a mano y se anotan en registro_cambios.csv.
"""
import csv, re
from pathlib import Path

E = Path(__file__).resolve().parent.parent / "datos" / "etiquetas"
if (E / "registro_cambios.csv").exists() and len(open(E / "registro_cambios.csv", encoding="utf-8").read().splitlines()) > 1:
    raise SystemExit("Ya hay correcciones en registro_cambios.csv: no se regenera etiquetas_corregidas.csv.")
filas = list(csv.DictReader(open(E / "etiquetas_originales.csv", encoding="utf-8-sig")))

REVISAR = {
    "17062025192518.WAV": ("baja", "Sin nombre de colmena: se asignó a la C09 por la hora. La nota cita otro archivo (17062025192519.WAV)."),
    "17062025191220.WAV": ("media", "El archivo se llamaba «Colmena 3 - duda». Después el apicultor confirmó que está sin reina: falta saber cuándo y cómo."),
}
AUDIO = {
    "18032025191242.WAV": "Toma cortada (29 s). En la versión anterior se duplicó para llegar a 58 s.",
    "16062025193402.WAV": "Toma corta (27,5 s). En la versión anterior se duplicó.",
}
cuenta = {}
for r in filas:
    cuenta[(r["apiario"], r["colmena"])] = cuenta.get((r["apiario"], r["colmena"]), 0) + 1

cols = ["archivo", "fecha_hora_grabador", "fecha_real", "fuente_fecha", "apiario", "colmena", "estado", "estado_original", "confianza_etiqueta",
        "revisar", "motivo_revision", "problema_audio", "nombre_dado_en_campo", "notas_originales"]
with open(E / "etiquetas_corregidas.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    for r in sorted(filas, key=lambda r: r["fecha_hora"]):
        a = r["archivo_original"]
        m = re.search(r"Archivo (?:etiquetado|original): ([^,]+?\.WAV)", r["notas"])
        conf, motivo = REVISAR.get(a, ("alta", ""))
        motivos = [motivo] if motivo else []
        if r["apiario"] == "Marzo":
            motivos.append("«Marzo» es el mes, no el nombre del apiario: falta saber cuál es.")
        if cuenta[(r["apiario"], r["colmena"])] > 1:
            motivos.append("La misma colmena se grabó dos veces (18 y 19 de marzo).")
        w.writerow({
            "archivo": a, "fecha_hora_grabador": r["fecha_hora"],
            "fecha_real": r["fecha_hora"][:10], "fuente_fecha": "reloj del grabador", "apiario": r["apiario"], "colmena": r["colmena"],
            "estado": "sin_reina" if r["estado"].startswith("sin_reina") else "con_reina",
            "estado_original": r["estado"], "confianza_etiqueta": conf,
            "revisar": "sí" if motivos else "no", "motivo_revision": " ".join(motivos),
            "problema_audio": AUDIO.get(a, ""), "nombre_dado_en_campo": m.group(1) if m else "",
            "notas_originales": r["notas"],
        })

with open(E / "registro_cambios.csv", "w", newline="", encoding="utf-8") as f:
    csv.writer(f).writerow(["fecha", "archivo", "campo", "valor_anterior", "valor_nuevo", "motivo", "confirmado_por"])
print("listo")
