"""Statistik deskriptif SIMULASI, bukan hasil eksperimen."""
import csv
from pathlib import Path
from statistics import mean

path = Path(__file__).resolve().parents[1] / "data/simulasi/responden.csv"
with path.open(encoding="utf-8", newline="") as f:
    rows = list(csv.DictReader(f))
if not rows or any(r["status_data"] != "simulasi" for r in rows):
    raise ValueError("Hanya data simulasi diperbolehkan")
print("SIMULASI — bukan hasil eksperimen aktual")
print("Jumlah baris:", len(rows))
for key in ("sampel_tegak", "selisih_baseline_deg", "selisih_sudut_deg", "peringatan", "durasi_detik"):
    vals = [float(r[key]) for r in rows]
    print(f"{key}: rata-rata={mean(vals):.3f}; min={min(vals):.3f}; maks={max(vals):.3f}")
    if key in ("peringatan", "durasi_detik"):
        print(f"  total={sum(vals):.0f}")
