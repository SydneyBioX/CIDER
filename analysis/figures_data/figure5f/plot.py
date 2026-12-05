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

def draw_substate_consistency(ax: matplotlib.axes.Axes, substate: pd.DataFrame) -> None:
    label_panel(ax, 'f')
    order = ['low hyperproliferation', 'mid hyperproliferation', 'high hyperproliferation']
    labels = ['Low', 'Intermediate', 'High']
    data = substate.copy()
    data['order'] = pd.Categorical(data['substate'], categories=order, ordered=True)
    values = [data.loc[data['substate'].eq(name), 'mean_score_shift'].to_numpy() for name in order]
    violin = ax.violinplot(values, positions=np.arange(3), widths=0.75, showextrema=False, bw_method='scott')
    for body in violin['bodies']:
        body.set_facecolor(COL['good'])
        body.set_edgecolor(COL['good'])
        body.set_alpha(0.25)
    rng = np.random.default_rng(20260804)
    for i, state_name in enumerate(order):
        vals = data.loc[data['substate'].eq(state_name), 'mean_score_shift'].to_numpy()
        jitter = rng.uniform(-0.13, 0.13, size=len(vals))
        ax.scatter(np.full(len(vals), i) + jitter, vals, s=15, color=COL['good'], alpha=0.78, edgecolor='white', linewidth=0.45, zorder=3)
        mean = vals.mean()
        ax.plot([i - 0.18, i + 0.18], [mean, mean], color='black', linewidth=1.6, zorder=4)
    ax.axhline(0, color='black', linewidth=1.5, zorder=5)
    ax.set_yticks([-0.02, -0.015, -0.01, -0.005, 0], ['-0.020', '-0.015', '-0.010', '-0.005', '0'])
    ax.get_yticklabels()[-1].set_fontweight('bold')
    ax.set_xticks(range(3), labels)
    ax.set_ylabel('Disease-score change')
    ax.set_xlabel('Hyperproliferation substate')
    ax.set_xlim(-0.45, 2.45)
    ax.set_ylim(-0.0225, 0.002)
    ax.set_axisbelow(True)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.pdf'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    substate = pd.read_csv(DATA / 'patient_substates.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(9.8, 5.6))
    gs = fig.add_gridspec(2, 3, left=0.125, right=0.985, bottom=0.105, top=0.945, wspace=0.72, hspace=0.36)
    draw_substate_consistency(fig.add_subplot(gs[1, 2]), substate)
    save(fig, 'Figure5f')
if __name__ == '__main__':
    main()
