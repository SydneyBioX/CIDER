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
COLORS = dict(zip(METHODS, ['#C46B37', '#356FA2', '#9290B7', '#756E9E', '#554B80', '#B6AFCF']))
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'font.size': 8, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': INK, 'xtick.color': INK, 'ytick.color': INK, 'axes.linewidth': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'xtick.major.size': 2.6, 'ytick.major.size': 2.6, 'axes.labelsize': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8, 'legend.frameon': False, 'svg.fonttype': 'none', 'pdf.fonttype': 42, 'ps.fonttype': 42, 'figure.facecolor': 'white', 'savefig.facecolor': 'white'})

def clean_axis(ax):
    ax.set_axisbelow(True)
    ax.grid(axis='y', lw=0.45, color=GRID)

def panel_label(fig, x, y, label):
    fig.text(x, y, label, fontsize=10, fontweight='bold', va='top')

def cycle_panel(ax, repeats):
    groups = ['Exploratory base', 'Exploratory cycle', 'Conservative base', 'Conservative cycle']
    positions = [0, 0.8, 2, 2.8]
    means = repeats.groupby(['group', 'repeat_id']).mean(numeric_only=True)['mean_reverse_pearson']
    rng = np.random.default_rng(253)
    values = [repeats.loc[repeats.group == g, 'mean_reverse_pearson'].to_numpy() for g in groups]
    violins = ax.violinplot(values, positions=positions, widths=0.63, showextrema=False, bw_method=0.35)
    for i, (body, vals, pos) in enumerate(zip(violins['bodies'], values, positions)):
        color = COLORS[METHODS[i // 2]]
        body.set_facecolor(color)
        body.set_edgecolor(color)
        body.set_alpha(0.1 if i % 2 == 0 else 0.17)
        body.set_linewidth(0.6)
        ax.scatter(pos + rng.uniform(-0.17, 0.17, len(vals)), vals, s=7.5, color=color, alpha=0.65, linewidths=0.15, edgecolors='white', zorder=2)
    summary = []
    for i, mode in enumerate(['Exploratory', 'Conservative']):
        start = i * 2
        left, right = (means.loc[groups[start]], means.loc[groups[start + 1]])
        colour = COLORS[METHODS[i]]
        for repeat_id, dx in zip(left.index, np.linspace(-0.11, 0.11, 5)):
            xs = [positions[start] + dx, positions[start + 1] + dx]
            ys = [left[repeat_id], right[repeat_id]]
            ax.plot(xs, ys, lw=0.65, color=colour, alpha=0.7, zorder=4)
            ax.scatter(xs, ys, s=24, color=['white', colour], edgecolors=colour, linewidths=0.8, zorder=5)
        gain = (right.mean() / left.mean() - 1) * 100
        centre = np.mean(positions[start:start + 2])
        summary.append({'mode': mode, 'base': left.mean(), 'cycle': right.mean(), 'gain_pct': gain})
    ax.set(xticks=positions, xticklabels=['Base', 'Cycle', 'Base', 'Cycle'], xlim=(-0.52, 3.32), ylim=(-0.16, 1.1), yticks=[0, 0.2, 0.4, 0.6], ylabel='Mean reverse Pearson')
    clean_axis(ax)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    fig.savefig(FIGURES / (name + '.pdf'), bbox_inches='tight')
    plt.close(fig)

def main():
    fig = plt.figure(figsize=(7.2, 9.4))
    repeats = pd.read_csv(DATA / 'cycle_repeats.csv', float_precision='round_trip')
    panel_label(fig, 0.025, 0.983, 'a')
    cycle_panel(fig.add_axes([0.078, 0.755, 0.274, 0.189]), repeats)
    save(fig, 'Figure3a')
if __name__ == '__main__':
    main()
