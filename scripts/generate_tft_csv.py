#!/usr/bin/env python3
"""Generate dense synthetic TFT I-V CSV files (S-shaped on semilog).

Creates two files in ../data/:
- tft_oxide_nmos_iv_curve.csv
- tft_ltps_pmos_iv_curve.csv

No external libraries required.
"""
import math
from pathlib import Path

OUT_DIR = Path(__file__).resolve().parent.parent / "data"
OUT_DIR.mkdir(parents=True, exist_ok=True)

def logistic_iv(vg_array, vth, k, ioff=1e-12, imax=1e-3):
    """Return list of Id values for given Vg array using a logistic curve.
    Id = Ioff + (Imax - Ioff) / (1 + exp(-k*(vg - vth)))
    """
    ids = []
    for vg in vg_array:
        val = ioff + (imax - ioff) / (1.0 + math.exp(-k * (vg - vth)))
        ids.append(val)
    return ids

def frange(start, stop, steps):
    step = (stop - start) / float(steps - 1)
    return [start + i * step for i in range(steps)]

def write_csv(path, header, rows):
    with open(path, 'w') as f:
        f.write(header + '\n')
        for r in rows:
            f.write(','.join(r) + '\n')

def generate_oxide_nmos():
    # OXIDE (NMOS) sampling: Vg from -13.0 to 8.0 (dense)
    vg_list = frange(-13.0, 8.0, 201)
    cells = [
        ("OXIDE_NMOS_001", 0.35, 7.0),
        ("OXIDE_NMOS_002", 0.30, 6.5),
        ("OXIDE_NMOS_003", 0.40, 6.0),
        ("OXIDE_NMOS_004", 0.45, 7.5),
        ("OXIDE_NMOS_005", 0.33, 6.2),
    ]
    header = "Cell ID,Material,Type,Vg,Id"
    rows = []
    for cid, vth, k in cells:
        ids = logistic_iv(vg_list, vth, k)
        for vg, idv in zip(vg_list, ids):
            rows.append([cid, "OXIDE", "NMOS", f"{vg:.4f}", f"{idv:.6e}"])
    write_csv(OUT_DIR / "tft_oxide_nmos_iv_curve.csv", header, rows)

def generate_ltps_pmos():
    # LTPS (PMOS) sampling: Vg from -13.0 to 8.0 (dense)
    vg_list = frange(-13.0, 8.0, 201)
    # For PMOS, Id increases as Vg becomes more negative, so we flip sign inside logistic
    cells = [
        ("LTPS_PMOS_001", -1.00, 6.5),
        ("LTPS_PMOS_002", -0.90, 6.0),
        ("LTPS_PMOS_003", -1.10, 6.8),
        ("LTPS_PMOS_004", -0.85, 5.8),
        ("LTPS_PMOS_005", -1.05, 6.2),
    ]
    header = "Cell ID,Material,Type,Vg,Id"
    rows = []
    for cid, vth, k in cells:
        # For PMOS, use logistic centered at vth but reverse the sign: we want larger Id at more negative Vg
        ids = []
        for vg in vg_list:
            val = 1e-12 + (1e-3 - 1e-12) / (1.0 + math.exp(-k * (vth - vg)))
            ids.append(val)
        for vg, idv in zip(vg_list, ids):
            rows.append([cid, "LTPS", "PMOS", f"{vg:.4f}", f"{idv:.6e}"])
    write_csv(OUT_DIR / "tft_ltps_pmos_iv_curve.csv", header, rows)

def main():
    print("Generating dense TFT CSVs in:", OUT_DIR)
    generate_oxide_nmos()
    generate_ltps_pmos()
    print("Done.")

if __name__ == '__main__':
    main()
