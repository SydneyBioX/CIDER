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
METHODS = ['CIDER-Exploratory', 'CIDER-Conservative', 'FAME', 'Gex2SGen', 'GxRNN', 'TransGEM']
LABELS = dict(zip(METHODS, ['CIDER-Exploratory', 'CIDER-Conservative', 'FAME', 'Gex2SGen', 'GxRNN', 'TransGEM']))
COLORS = dict(zip(METHODS, ['#C46B37', '#356FA2', '#9290B7', '#756E9E', '#554B80', '#B6AFCF']))
MARKERS = dict(zip(METHODS, ['o', 'o', 's', 'D', '^', 'v']))
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'font.size': 8, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': INK, 'xtick.color': INK, 'ytick.color': INK, 'axes.linewidth': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'xtick.major.size': 2.6, 'ytick.major.size': 2.6, 'axes.labelsize': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8, 'legend.frameon': False, 'svg.fonttype': 'none', 'pdf.fonttype': 42, 'ps.fonttype': 42, 'figure.facecolor': 'white', 'savefig.facecolor': 'white'})

def clean_axis(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y', lw=0.45, color=GRID)

def panel_label(fig, x, y, label):
    fig.text(x, y, label, fontsize=10, fontweight='bold', va='top')

def scatter_panel(ax, overall, which):
    specs = {'e': ('novelty', 'mean_reverse_pearson', 'Molecular novelty', 'Mean reverse Pearson', (-0.02, 1.035), (0.17, 0.53)), 'f': ('mean_qed', 'mean_sas', 'Mean QED', 'Mean SAS', (0.46, 0.91), (4.99, 2.7)), 'g': ('mean_max_tanimoto_to_train', 'scaffold_novelty', 'Mean max. Tanimoto to training set', 'Scaffold novelty', (0.18, 1.01), (0, 0.955))}
    xcol, ycol, xlabel, ylabel, xlim, ylim = specs[which]
    for method in METHODS[::-1]:
        x, y = overall.loc[method, [xcol, ycol]]
        ax.scatter([x], [y], s=45 if method.startswith('CIDER-') else 25, color=COLORS[method], marker=MARKERS[method], edgecolor='white', lw=0.55, zorder=3)
    ax.set(xlabel=xlabel, ylabel=ylabel, xlim=xlim, ylim=ylim)
    if which == 'e':
        ax.set_xticks([0, 0.5, 1])
        ax.set_yticks([0.2, 0.3, 0.4, 0.5])
    elif which == 'f':
        ax.set_xticks([0.5, 0.7, 0.9])
        ax.set_yticks([3, 3.5, 4, 4.5])
    else:
        ax.set_xticks([0.2, 0.4, 0.6, 0.8, 1])
        ax.set_yticks([0, 0.2, 0.4, 0.6, 0.8])
        ax.set_xlabel('Mean max. Tanimoto\nto training set', linespacing=1.2)
    clean_axis(ax)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    fig.savefig(FIGURES / (name + '.pdf'), bbox_inches='tight')
    plt.close(fig)

def main():
    fig = plt.figure(figsize=(7.2, 9.4))
    overall = pd.read_csv(DATA / 'benchmark.csv', index_col='method_id', float_precision='round_trip')
    panel_label(fig, 0.027999999999999997, 0.294, 'e')
    scatter_panel(fig.add_axes([0.078, 0.106, 0.237, 0.171]), overall, 'e')
    save(fig, 'Figure3e')
if __name__ == '__main__':
    main()
