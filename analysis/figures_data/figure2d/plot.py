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
    ax = fig.add_subplot(bottom[0, 0])
    ax.scatter(paired['tabular_pearson'], paired['ensemble_pearson'], s=5, color='#507EA5', alpha=0.22, linewidths=0)
    ax.plot([-0.55, 0.9], [-0.55, 0.9], '--', color='#536161', linewidth=0.8)
    ax.set(xlim=(-0.55, 0.9), ylim=(-0.55, 0.9), xlabel='Tabular ensemble', ylabel='Cross-family ensemble', xticks=[-0.5, 0, 0.5], yticks=[-0.5, 0, 0.5])
    ax.grid(color='#E4E9EB', linewidth=0.6)
    ax.set_axisbelow(True)
    ax.text(-0.2, 1.03, 'd', transform=ax.transAxes, fontsize=11, fontweight='bold')
    save(fig, 'Figure2d')
if __name__ == '__main__':
    main()
