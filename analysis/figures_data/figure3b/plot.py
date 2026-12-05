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
from matplotlib.colors import to_rgb
from matplotlib.lines import Line2D
from matplotlib.patches import Ellipse, FancyBboxPatch, Rectangle
INK = '#000000'
GRID = '#E7E9EC'
DEV_COLORS = {'Response Pearson': '#356FA2', 'Cycle loss': '#448D85', 'QED': '#C17C45', 'SAS': '#A085B6', 'Scaffold novelty': '#718743', 'Train similarity': '#A085B6', 'Molecular novelty': '#718743'}
DEV_METRICS = {'Exploratory': [('Response Pearson', 'mean_reverse_pearson', 1), ('Cycle loss', 'mean_cycle_score', -1), ('QED', 'mean_qed', 1), ('SAS', 'mean_sas', -1), ('Scaffold novelty', 'scaffold_novelty', 1)], 'Conservative': [('Response Pearson', 'mean_reverse_pearson', 1), ('Cycle loss', 'mean_cycle_score', -1), ('QED', 'mean_qed', 1), ('Train similarity', 'mean_max_tanimoto_to_train', -1), ('Molecular novelty', 'novelty', 1)]}
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'font.size': 8, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': INK, 'xtick.color': INK, 'ytick.color': INK, 'axes.linewidth': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'xtick.major.size': 2.6, 'ytick.major.size': 2.6, 'axes.labelsize': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8, 'legend.frameon': False, 'svg.fonttype': 'none', 'pdf.fonttype': 42, 'ps.fonttype': 42, 'figure.facecolor': 'white', 'savefig.facecolor': 'white'})

def clean_axis(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y', lw=0.45, color=GRID)

def panel_label(fig, x, y, label):
    fig.text(x, y, label, fontsize=10, fontweight='bold', va='top')

def development_panel(ax, data, mode, ylabel=False):
    stages = ['Base', '+Cycle', '+Quality', 'Pool 256', 'Pool 512'] if mode == 'Exploratory' else ['Base', '+Cycle', '+Quality']
    for name, metric, direction in DEV_METRICS[mode]:
        sub = data[(data['mode'] == mode) & (data['metric'] == metric)].set_index('stage').loc[stages]
        values = sub['value'].to_numpy()
        change = direction * (values - values[0]) / abs(values[0]) * 100
        label = {'Response Pearson': 'Pearson r', 'Molecular novelty': 'Novelty'}.get(name, name)
        ax.plot(range(len(stages)), change, marker='o', markersize=3.4, color=DEV_COLORS[name], lw=1, label=label, zorder=3)
    ax.axhline(0, color='#989DA2', lw=0.6)
    ax.set(xticks=range(len(stages)), xticklabels=[s.replace('Pool ', 'Pool\n').replace('+', '+\n') for s in stages], ylim=(-24, 128), yticks=[-20, 0, 40, 80, 120], xlim=(-0.18, len(stages) - 0.82))
    ax.tick_params(axis='x', labelsize=8)
    if ylabel:
        ax.set_ylabel('Direction-adjusted change\nfrom base (%)', labelpad=3)
    clean_axis(ax)
    ax.legend(loc='upper left', bbox_to_anchor=(-0.04, -0.23), ncol=2, fontsize=7.5, columnspacing=0.65, labelspacing=0.5, handlelength=1.1, handletextpad=0.3, borderaxespad=0)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    fig = plt.figure(figsize=(7.2, 9.4))
    development = pd.read_csv(DATA / 'development.csv', float_precision='round_trip')
    panel_label(fig, 0.383, 0.983, 'b')
    development_panel(fig.add_axes([0.437, 0.755, 0.235, 0.189]), development, 'Exploratory', True)
    save(fig, 'Figure3b')
if __name__ == '__main__':
    main()
