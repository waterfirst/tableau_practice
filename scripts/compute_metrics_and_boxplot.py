#!/usr/bin/env python3
"""Compute Ion, Ioff, Vth per Cell from TFT I-V CSVs and create boxplots.
Outputs:
  - data/tft_metrics_summary.csv
  - assets/screenshots/tft_metrics_boxplots.png
"""
import os
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
DATA_DIR = ROOT / 'data'
OUT_IMG = ROOT / 'assets' / 'screenshots' / 'tft_metrics_boxplots.png'
OUT_CSV = DATA_DIR / 'tft_metrics_summary.csv'

FILES = [DATA_DIR / 'tft_oxide_nmos_iv_curve.csv', DATA_DIR / 'tft_ltps_pmos_iv_curve.csv']

TARGETS = {
    'OXIDE': {'Ion_vg': 1.0, 'Ioff_vg': 0.0},
    'LTPS': {'Ion_vg': -2.5, 'Ioff_vg': 0.0},
}

rows = []
for f in FILES:
    if not f.exists():
        print('Missing file:', f)
        continue
    df = pd.read_csv(f)
    for cid, g in df.groupby('Cell ID'):
        g = g.sort_values('Vg')
        vg = g['Vg'].astype(float).values
        Id = g['Id'].astype(float).values
        # avoid zeros
        Id_safe = np.clip(Id, 1e-15, None)
        logI = np.log10(Id_safe)
        # compute Vth as Vg where d(logI)/dVg is maximal
        # use central finite diff
        deriv = np.gradient(logI, vg)
        idx = np.argmax(deriv)
        vth = float(vg[idx])
        mat = g['Material'].iloc[0]
        typ = g['Type'].iloc[0]
        # interpolation function for logI vs vg
        # if vg has duplicates, use unique
        vg_u, idx_u = np.unique(vg, return_index=True)
        logI_u = logI[idx_u]
        def interp_logI(target_vg):
            if target_vg <= vg_u.min():
                return logI_u[0]
            if target_vg >= vg_u.max():
                return logI_u[-1]
            return np.interp(target_vg, vg_u, logI_u)
        targets = TARGETS.get(mat, {'Ion_vg': 1.0, 'Ioff_vg': 0.0})
        logI_ion = interp_logI(targets['Ion_vg'])
        logI_ioff = interp_logI(targets['Ioff_vg'])
        ion = 10.0 ** logI_ion
        ioff = 10.0 ** logI_ioff
        rows.append({'Cell ID': cid, 'Material': mat, 'Type': typ, 'Vth': vth, 'Ion': ion, 'Ioff': ioff})

# write summary
if rows:
    outdf = pd.DataFrame(rows)
    outdf.to_csv(OUT_CSV, index=False)
    print('Wrote metrics CSV:', OUT_CSV)

    # prepare boxplots
    plt.figure(figsize=(12,6))
    mats = outdf['Material'].unique()

    # Vth boxplot
    ax1 = plt.subplot(1,3,1)
    data_vth = [outdf.loc[outdf['Material']==m, 'Vth'].values for m in mats]
    ax1.boxplot(data_vth, labels=mats)
    ax1.set_title('Vth distribution')
    ax1.set_ylabel('Vg (V)')

    # Ion boxplot (log scale shown as log10 values)
    ax2 = plt.subplot(1,3,2)
    data_ion = [np.log10(outdf.loc[outdf['Material']==m, 'Ion'].values) for m in mats]
    ax2.boxplot(data_ion, labels=mats)
    ax2.set_title('log10(Ion) distribution')
    ax2.set_ylabel('log10(Id)')

    # Ioff boxplot
    ax3 = plt.subplot(1,3,3)
    data_ioff = [np.log10(outdf.loc[outdf['Material']==m, 'Ioff'].values) for m in mats]
    ax3.boxplot(data_ioff, labels=mats)
    ax3.set_title('log10(Ioff) distribution')
    ax3.set_ylabel('log10(Id)')

    plt.tight_layout()
    OUT_IMG.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(OUT_IMG, dpi=150)
    plt.close()
    print('Wrote boxplot image:', OUT_IMG)
else:
    print('No metrics computed; no rows found.')
