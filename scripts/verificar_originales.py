"""Calcula o verifica las huellas SHA-256 de los audios originales.

Uso:
    python scripts/verificar_originales.py            # verifica contra huellas_sha256.csv
    python scripts/verificar_originales.py --generar  # crea huellas_sha256.csv (solo la primera vez)
    python scripts/verificar_originales.py --agregar  # suma los audios nuevos sin tocar los ya registrados
"""
import csv, hashlib, sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
ORIG = RAIZ / "datos" / "originales"
HUELLAS = ORIG / "huellas_sha256.csv"


def sha256(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def archivos():
    return sorted(p for p in ORIG.rglob("*") if p.suffix.lower() == ".wav")


if "--generar" in sys.argv:
    if HUELLAS.exists():
        sys.exit("Ya existe huellas_sha256.csv: no se sobrescribe.")
    with open(HUELLAS, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["archivo", "bytes", "sha256"])
        for p in archivos():
            w.writerow([p.relative_to(ORIG).as_posix(), p.stat().st_size, sha256(p)])
    print(f"Huellas generadas: {len(archivos())} archivos")
elif "--agregar" in sys.argv:
    ya = {r["archivo"] for r in csv.DictReader(open(HUELLAS, encoding="utf-8"))}
    nuevos = [p for p in archivos() if p.relative_to(ORIG).as_posix() not in ya]
    with open(HUELLAS, "a", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        for p in nuevos:
            w.writerow([p.relative_to(ORIG).as_posix(), p.stat().st_size, sha256(p)])
    print(f"Agregados {len(nuevos)} archivos")
else:
    esperado = {r["archivo"]: r["sha256"] for r in csv.DictReader(open(HUELLAS, encoding="utf-8"))}
    actual = {p.relative_to(ORIG).as_posix(): p for p in archivos()}
    mal = [a for a in esperado if a not in actual or sha256(actual[a]) != esperado[a]]
    extra = [a for a in actual if a not in esperado]
    print(f"Revisados {len(esperado)}: {len(esperado) - len(mal)} intactos, {len(mal)} faltan o cambiaron, {len(extra)} sin registrar")
    for a in mal: print("  CAMBIÓ O FALTA:", a)
    for a in extra: print("  SIN REGISTRAR:", a)
    sys.exit(1 if mal or extra else 0)
