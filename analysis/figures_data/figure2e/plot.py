import os
import tempfile
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR', str(Path(tempfile.gettempdir()) / 'cider_panel_matplotlib'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
ROOT = Path(__file__).resolve().parent
DATA = ROOT / 'data'
FIGURES = ROOT / 'figures'
FIGURES.mkdir(exist_ok=True)
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'font.size': 10, 'axes.labelsize': 10, 'xtick.labelsize': 9.5, 'ytick.labelsize': 10, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 0.7, 'svg.fonttype': 'none', 'pdf.fonttype': 42})

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    paired = pd.read_csv(DATA / 'paired_records.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(7.2, 5.6))
    top = fig.add_gridspec(1, 3, left=0.265, right=0.98, bottom=0.56, top=0.94, wspace=0.32)
    bottom = fig.add_gridspec(1, 2, left=0.11, right=0.98, bottom=0.12, top=0.4, wspace=0.4)
    ax = fig.add_subplot(bottom[0, 1])
    values = np.sort(paired['mse_improvement'].to_numpy())
    cdf = np.arange(1, len(values) + 1) / len(values)
    ax.step(values, cdf, where='post', color='#269F92', linewidth=1.3)
    ax.fill_between(values, 0, cdf, step='post', color='#269F92', alpha=0.1)
    ax.axvline(0, color='#536161', ls='--', lw=0.8)
    ax.set(xlim=(-0.14, 0.355), ylim=(-0.01, 1.04), xlabel='Tabular MSE − ensemble MSE', ylabel='Cumulative fraction', yticks=[0, 0.25, 0.5, 0.75, 1])
    ax.grid(axis='y', color='#E4E9EB', linewidth=0.6)
    ax.set_axisbelow(True)
    ax.text(-0.21, 1.03, 'e', transform=ax.transAxes, fontsize=11, fontweight='bold')
    save(fig, 'Figure2e')
if __name__ == '__main__':
    main()
