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

def draw_module_fingerprint(ax: matplotlib.axes.Axes, module: pd.DataFrame) -> None:
    label_panel(ax, 'd')
    sub = module.copy()
    order = ['Hyperproliferation', 'IFN/JAK-STAT', 'Inflammatory keratinocyte', 'NFkB/TNF stress']
    sub['order'] = pd.Categorical(sub['module'], categories=order, ordered=True)
    sub = sub.sort_values('order')
    y = np.arange(len(sub))[::-1]
    values = sub['mean_directional_module_reversal'].to_numpy()
    ax.axvline(0, color=COL['dark'], linewidth=0.7, linestyle=(0, (3, 2)))
    ax.barh(y, values, height=0.6, color=['#CC7A22' if name == 'Hyperproliferation' else '#A0A0A0' for name in sub['module']], zorder=2)
    ax.set_yticks(y, [x.replace('/', '/\n') if x == 'IFN/JAK-STAT' else x.replace(' ', '\n', 1) for x in sub['module']])
    ax.set_xlabel('Directional module reversal')
    ax.set_xlim(-0.035, 0.085)
    ax.set_xticks([-0.02, 0.0, 0.04, 0.08])
    ax.tick_params(axis='y', length=0)
    ax.set_axisbelow(True)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.pdf'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    module = pd.read_csv(DATA / 'modules.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(9.8, 5.6))
    gs = fig.add_gridspec(2, 3, left=0.125, right=0.985, bottom=0.105, top=0.945, wspace=0.72, hspace=0.36)
    draw_module_fingerprint(fig.add_subplot(gs[1, 0]), module)
    save(fig, 'Figure5d')
if __name__ == '__main__':
    main()
