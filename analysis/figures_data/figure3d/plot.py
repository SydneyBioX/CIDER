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
MUTED = '#000000'
METHODS = ['CIDER-Exploratory', 'CIDER-Conservative', 'FAME', 'Gex2SGen', 'GxRNN', 'TransGEM']
LABELS = dict(zip(METHODS, ['CIDER-Exploratory', 'CIDER-Conservative', 'FAME', 'Gex2SGen', 'GxRNN', 'TransGEM']))
GROUPS = [('Generation', '#D7E8F3', '#2983AF', '#F1F8FC'), ('Drug-like properties', '#FBE3DB', '#DA624C', '#FFF4EE'), ('Chemical structure', '#FFF0D3', '#D6A43C', '#FFFBE4'), ('Response recovery', '#D8EBDD', '#3A8E58', '#F0F8EC')]
METRICS = [('validity', 'Validity', 0, 'higher', 'unit'), ('novelty', 'Novelty', 0, 'higher', 'unit'), ('uniqueness', 'Uniqueness', 0, 'higher', 'unit'), ('internal_diversity', 'Internal diversity', 0, 'higher', 'unit'), ('lipinski_rate', 'Lipinski pass rate', 1, 'higher', 'unit'), ('mean_hba', 'HBA', 1, 'context', 'range'), ('mean_hbd', 'HBD', 1, 'context', 'range'), ('mean_logp', 'logP', 1, 'context', 'range'), ('mean_mw', 'MW', 1, 'context', 'range'), ('mean_qed', 'QED', 1, 'higher', 'unit'), ('mean_tpsa', 'TPSA', 1, 'context', 'range'), ('mean_rotatable_bonds', 'Rotatable bonds', 1, 'context', 'range'), ('mean_sas', 'SAS', 1, 'lower', 'sas'), ('scaffold_novelty', 'Scaffold novelty', 2, 'higher', 'unit'), ('mean_tanimoto_to_source', 'Source Tanimoto', 2, 'context', 'unit'), ('mean_max_tanimoto_to_train', 'Train max Tanimoto', 2, 'context', 'unit'), ('top5_mean_reverse_pearson', 'Top-5 Pearson', 3, 'higher', 'pearson'), ('mean_reverse_mse', 'Mean MSE', 3, 'lower', 'range'), ('mean_reverse_pearson', 'Mean Pearson', 3, 'higher', 'pearson'), ('best_reverse_pearson', 'Best Pearson', 3, 'higher', 'pearson'), ('mean_cycle_score', 'Cycle loss', 3, 'lower', 'range')]
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'font.size': 8, 'text.color': INK, 'axes.labelcolor': INK, 'axes.edgecolor': INK, 'xtick.color': INK, 'ytick.color': INK, 'axes.linewidth': 0.6, 'axes.spines.top': False, 'axes.spines.right': False, 'xtick.major.width': 0.5, 'ytick.major.width': 0.5, 'xtick.major.size': 2.6, 'ytick.major.size': 2.6, 'axes.labelsize': 8, 'xtick.labelsize': 8, 'ytick.labelsize': 8, 'legend.fontsize': 8, 'legend.frameon': False, 'svg.fonttype': 'none', 'pdf.fonttype': 42, 'ps.fonttype': 42, 'figure.facecolor': 'white', 'savefig.facecolor': 'white'})

def panel_label(fig, x, y, label):
    fig.text(x, y, label, fontsize=10, fontweight='bold', va='top')

def matrix_scores(overall):
    records = []
    for metric, label, group, direction, scale in METRICS:
        vals = overall[metric]
        bounds = {'unit': (0, 1), 'sas': (1, 10), 'pearson': (-1, 1)}
        lo, hi = bounds[scale] if scale in bounds else (float(vals.min()), float(vals.max()))
        z = (vals - lo) / (hi - lo) if hi > lo else vals * 0 + 0.5
        if direction == 'lower':
            z = 1 - z
        assert ((z >= -1e-08) & (z <= 1 + 1e-08)).all(), metric
        for method in METHODS:
            records.append(dict(method_id=method, display_name=LABELS[method], metric=metric, label=label, group=GROUPS[group][0], direction=direction, scale=scale, lower_bound=lo, upper_bound=hi, raw_value=vals[method], encoded_value=float(np.clip(z[method], 0, 1))))
    return pd.DataFrame(records)

def glyph(ax, x, y, score, group, width=0.84):
    diameter = width * np.sqrt(0.045 + 0.955 * score)
    a = ax.get_position()
    ratio = a.width * ax.figure.get_figwidth() / np.diff(ax.get_xlim())[0] / (a.height * ax.figure.get_figheight() / np.diff(ax.get_ylim())[0])
    height = diameter * abs(ratio)
    _, _, dark, light = GROUPS[group]
    rgb = (1 - score) * np.array(to_rgb(dark)) + score * np.array(to_rgb(light))
    if group in (0, 2) and score >= 0.8:
        patch = FancyBboxPatch((x - diameter / 2, y - height / 2), diameter, height, boxstyle='round,pad=0,rounding_size=0.075', fc=rgb, ec=INK, lw=0.48)
    else:
        patch = Ellipse((x, y), diameter, height, fc=rgb, ec=INK, lw=0.48)
    ax.add_patch(patch)

def metric_matrix(ax, overall, encoded):
    xs, x, last_group = ([], 0.0, 0)
    for _, _, group, _, _ in METRICS:
        if group != last_group:
            x += 0.42
        xs.append(x)
        x += 1
        last_group = group
    bar_x = xs[-1] - 0.42
    end = bar_x + 3.45
    ax.set(xlim=(-6.9, end + 0.1), ylim=(-3.8, 12.0))
    ax.axis('off')
    for group, (name, pastel, _, _) in enumerate(GROUPS):
        members = [i for i, (_, _, g, _, _) in enumerate(METRICS) if g == group]
        left = xs[members[0]] - 0.48
        right = xs[members[-1]] + 0.48 if group != 3 else end
        ax.add_patch(Rectangle((left, 10.7), right - left, 1.0, fc=pastel, ec='none'))
        header = 'Chemical\nstructure' if group == 2 else name
        ax.text((left + right) / 2, 11.2, header, ha='center', va='center', fontsize=7.5, linespacing=1.0)
    for i, (metric, label, group, direction, _) in enumerate(METRICS):
        if metric != 'mean_cycle_score':
            display_label = label + ('*' if direction == 'context' else '')
            ax.text(xs[i], 6.12, display_label, rotation=55, ha='left', va='bottom', rotation_mode='anchor', fontsize=7.5)
        else:
            ax.text(xs[i] + 0.6, 6.12, 'Cycle consistency', rotation=55, ha='left', va='bottom', rotation_mode='anchor', fontsize=7.5)
    lookup = encoded.set_index(['method_id', 'metric'])
    for row, method in enumerate(METHODS):
        y = 5.43 - row * 0.99
        if row % 2 == 0:
            ax.add_patch(Rectangle((-6.85, y - 0.46), end + 6.85, 0.92, fc='#F0F1F2', ec='none'))
        ax.text(-6.6, y, LABELS[method], fontsize=7.5, ha='left', va='center', color=INK, fontweight='bold' if row < 2 else 'normal')
        for i, (metric, _, group, _, _) in enumerate(METRICS):
            record = lookup.loc[method, metric]
            score = record.encoded_value
            if metric != 'mean_cycle_score':
                glyph(ax, xs[i], y, score, group)
            else:
                ax.add_patch(Rectangle((bar_x, y - 0.28), 2.0, 0.56, ec='#C4CDC4', fc='#EFF4EF', lw=0.45))
                ax.add_patch(Rectangle((bar_x, y - 0.28), max(0.022, 2.0 * score), 0.56, ec='none', fc='#71AD7B'))
    for group, (name, _, _, _) in enumerate(GROUPS):
        starts = [-6.2, 1.3, 9.2, 16.0]
        start = starts[group]
        ax.text(start, -0.73, name, fontsize=7.5, va='top', fontweight='bold')
        for j, score in enumerate([0, 0.25, 0.5, 0.75, 1]):
            xx = start + 0.25 + j * 0.98
            glyph(ax, xx, -1.76, score, group, width=0.82)
            ax.text(xx, -2.34, f'{score:g}', fontsize=7.5, ha='center', va='top', color=MUTED)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    fig = plt.figure(figsize=(7.2, 9.4))
    overall = pd.read_csv(DATA / 'benchmark.csv', index_col='method_id', float_precision='round_trip')
    panel_label(fig, 0.025, 0.638, 'd')
    metric_matrix(fig.add_axes([0.025, 0.32, 0.954, 0.306]), overall, matrix_scores(overall))
    save(fig, 'Figure3d')
if __name__ == '__main__':
    main()
