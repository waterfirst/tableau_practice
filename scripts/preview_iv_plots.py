#!/usr/bin/env python3
"""Generate preview PNGs for TFT I-V CSVs.
Saves:
  assets/screenshots/tft_oxide_preview.png
  assets/screenshots/tft_ltps_preview.png
"""
import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(__file__))
DATA_DIR = os.path.join(ROOT, 'data')
OUT_DIR = os.path.join(ROOT, 'assets', 'screenshots')
os.makedirs(OUT_DIR, exist_ok=True)

FILES = {
    'oxide': os.path.join(DATA_DIR, 'tft_oxide_nmos_iv_curve.csv'),
    'ltps': os.path.join(DATA_DIR, 'tft_ltps_pmos_iv_curve.csv'),
}

def make_preview(path, out_path, title, max_lines=4):
    df = pd.read_csv(path)
    if df.empty:
        print('No data in', path)
        return
    cells = sorted(df['Cell ID'].unique())
    # pick up to max_lines evenly
    if len(cells) > max_lines:
        idxs = [int(i) for i in np.linspace(0, len(cells)-1, max_lines)]
        sample_cells = [cells[i] for i in idxs]
    else:
        sample_cells = cells

    plt.figure(figsize=(10,5))
    for cid in sample_cells:
        sub = df[df['Cell ID'] == cid]
        # ensure numeric and sorted by Vg
        sub = sub.sort_values('Vg')
        Vg = sub['Vg'].astype(float).values
        Id = sub['Id'].astype(float).values
        # avoid zeros for log scale
        Id_safe = Id.copy()
        Id_safe[Id_safe <= 0] = 1e-15
        plt.plot(Vg, Id_safe, marker='o', markersize=3, linewidth=1, label=cid)

    plt.yscale('log')
    plt.xlabel('Vg (V)')
    plt.ylabel('Id (A), log scale')
    plt.title(title)
    plt.grid(which='both', linestyle='--', linewidth=0.5, alpha=0.6)
    plt.legend(loc='best', fontsize='small')
    plt.tight_layout()
    plt.savefig(out_path, dpi=150)
    plt.close()
    print('Wrote', out_path)

if __name__ == '__main__':
    for key, path in FILES.items():
        if not os.path.exists(path):
            print('Missing file:', path)
            continue
        out_png = os.path.join(OUT_DIR, f'tft_{key}_preview.png')
        title = 'TFT I-V Preview - ' + key.upper()
        make_preview(path, out_png, title)
