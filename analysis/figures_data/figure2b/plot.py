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
ORDER = ['Cross-family ensemble', 'Tabular ensemble', 'Averaged token', 'CIGER', 'DeepCE', 'DeepICER', 'Baseline']
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'font.size': 10, 'axes.labelsize': 10, 'xtick.labelsize': 9.5, 'ytick.labelsize': 10, 'axes.spines.top': False, 'axes.spines.right': False, 'axes.linewidth': 0.7, 'svg.fonttype': 'none', 'pdf.fonttype': 42})

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    benchmark = pd.read_csv(DATA / 'benchmark.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(7.2, 5.6))
    top = fig.add_gridspec(1, 3, left=0.265, right=0.98, bottom=0.56, top=0.94, wspace=0.32)
    bottom = fig.add_gridspec(1, 2, left=0.11, right=0.98, bottom=0.12, top=0.4, wspace=0.4)
    for i, (metric, label) in enumerate([('pearson', 'Pearson correlation'), ('cosine', 'Cosine similarity'), ('mse', 'Negative mean\nsquared error')]):
        if i != 1:
            continue
        ax = fig.add_subplot(top[0, i])
        values = benchmark.loc[benchmark['metric'].eq(metric)].set_index('label').loc[ORDER]
        if metric == 'mse':
            values = values.copy()
            low, high = (values['ci95_low'].copy(), values['ci95_high'].copy())
            values['mean'] = -values['mean']
            values['ci95_low'], values['ci95_high'] = (-high, -low)
        for y, (_, row) in enumerate(values.iterrows()):
            ax.errorbar(row['mean'], y, xerr=[[row['mean'] - row['ci95_low']], [row['ci95_high'] - row['mean']]], fmt='o', markersize=5, markerfacecolor='black', markeredgecolor='black', markeredgewidth=0.5, ecolor='#45545B', elinewidth=1, capsize=2)
        ax.set_yticks(range(7), ORDER if i == 0 else [''] * 7)
        ax.invert_yaxis()
        ax.set_xlabel(label)
        ax.grid(axis='x', color='#EDF0F1', linewidth=0.5)
        ax.set_xticks([0.23, 0.25, 0.27] if metric != 'mse' else [-0.84, -0.81, -0.78])
        ax.set_axisbelow(True)
        ax.tick_params(axis='y', length=3 if i == 0 else 0, labelrotation=0)
        ax.spines['left'].set_visible(i == 0)
        fig.text([0.025, 0.51, 0.77][i], 0.975, 'abc'[i], fontsize=12, fontweight='bold', va='top')
    save(fig, 'Figure2b')
if __name__ == '__main__':
    main()
