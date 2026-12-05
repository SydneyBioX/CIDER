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
from matplotlib.colors import LinearSegmentedColormap
from matplotlib.patches import Patch
matplotlib.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'svg.fonttype': 'none', 'pdf.fonttype': 42, 'font.size': 9, 'axes.titlesize': 9, 'axes.labelsize': 9, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'text.color': 'black', 'axes.labelcolor': 'black', 'xtick.color': 'black', 'ytick.color': 'black', 'axes.spines.right': False, 'axes.spines.top': False, 'axes.linewidth': 0.55, 'xtick.major.width': 0.45, 'ytick.major.width': 0.45, 'xtick.major.size': 3, 'ytick.major.size': 3, 'savefig.facecolor': 'white', 'figure.facecolor': 'white'})
COL = {'PP': '#C45757', 'PN': '#3F719C', 'NS': '#8D9896', 'good': '#218C83', 'good_light': '#DCEEEA', 'bad': '#C66A62', 'neutral': '#6C7978', 'dark': '#283333', 'grid': '#DDE5E2', 'purple': '#8A6CA5'}

def label_panel(ax: matplotlib.axes.Axes, label: str) -> None:
    ax.text(-0.16, 1.08, label, transform=ax.transAxes, fontsize=12, fontweight='bold', va='top', ha='left')

def draw_umap(ax: matplotlib.axes.Axes, umap: pd.DataFrame) -> None:
    label_panel(ax, 'a')
    names = {'NS': 'Normal skin', 'PN': 'Non-lesional', 'PP': 'Lesional'}
    for group in ['NS', 'PN', 'PP']:
        sub = umap[umap['sample_group'].eq(group)]
        ax.scatter(sub['umap_1'], sub['umap_2'], s=2.0, color=COL[group], alpha=0.36 if group != 'PP' else 0.42, linewidths=0, label=names[group], rasterized=False)
    ax.set_xlabel('UMAP 1')
    ax.set_ylabel('UMAP 2')
    ax.set_ylim(top=30)
    ax.legend(loc='upper left', bbox_to_anchor=(0, 1.01), frameon=False, fontsize=8, markerscale=3.2, handletextpad=0.4, borderpad=0.2)
    ax.grid(False)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.pdf'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    umap = pd.read_csv(DATA / 'embedding.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(9.8, 5.6))
    gs = fig.add_gridspec(2, 3, left=0.125, right=0.985, bottom=0.105, top=0.945, wspace=0.72, hspace=0.36)
    draw_umap(fig.add_subplot(gs[0, 0]), umap)
    save(fig, 'Figure5a')
if __name__ == '__main__':
    main()
