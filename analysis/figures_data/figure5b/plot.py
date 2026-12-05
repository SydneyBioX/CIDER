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

def draw_celltype_bars(ax: matplotlib.axes.Axes, state: pd.DataFrame) -> None:
    label_panel(ax, 'b')
    order = ['keratinocyte', 't_cell', 'mast_cell', 'pericyte_smooth_muscle', 'fibroblast', 'melanocyte', 'endothelial', 'unknown', 'myeloid_dc']
    sub = state.set_index('cell_type').loc[order]
    y = np.arange(len(sub))
    ax.barh(y - 0.18, sub['axis_reversal'], height=0.34, color=COL['good'], label='Axis reversal')
    ax.barh(y + 0.18, sub['directional_reversal_score'], height=0.34, color=COL['PN'], label='Directional reversal')
    labels = ['Keratinocyte', 'T cell', 'Mast cell', 'Pericyte / SMC', 'Fibroblast', 'Melanocyte', 'Endothelial', 'Unknown', 'Myeloid / DC']
    ax.set_yticks(y, labels)
    ax.get_yticklabels()[0].set_fontweight('bold')
    ax.set_ylim(8.6, -2.7)
    ax.vlines(0, -0.5, 8.6, color='black', linewidth=0.7)
    ax.set_xlabel('Reversal score')
    ax.tick_params(axis='y', length=0)
    ax.legend(frameon=False, fontsize=8, loc='upper left', borderaxespad=0.2)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.pdf'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    state = pd.read_csv(DATA / 'cell_types.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(9.8, 5.6))
    gs = fig.add_gridspec(2, 3, left=0.125, right=0.985, bottom=0.105, top=0.945, wspace=0.72, hspace=0.36)
    draw_celltype_bars(fig.add_subplot(gs[0, 1]), state)
    save(fig, 'Figure5b')
if __name__ == '__main__':
    main()
