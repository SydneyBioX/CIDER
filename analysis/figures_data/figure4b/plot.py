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
from matplotlib.patches import Rectangle
plt.rcParams.update({'font.family': 'sans-serif', 'font.sans-serif': ['Arimo', 'DejaVu Sans'], 'font.size': 9, 'svg.fonttype': 'none', 'pdf.fonttype': 42})
CANDIDATE_COLORS = {'PSO-A2': '#CC7A22', 'AML-A1': '#7B61A8', 'MM-C1': '#0072B2'}

def evidence():
    data = pd.read_csv(DATA / 'candidate_evidence.csv', float_precision='round_trip')
    data['raw_value'] = data['raw_value'].replace({'True': '1', 'False': '0'}).astype(float)
    candidates = ['PSO-A2', 'AML-A1', 'MM-C1']
    metrics = ['External reversal rank', 'Disease-gene correction', 'Target-chemistry support', 'Drug-likeness', 'New to training set']
    values = data.pivot(index='candidate', columns='reader_facing_metric', values='raw_value').loc[candidates, metrics].astype(float)
    scaled = 0.22 + 0.78 * (values - values.min()) / (values.max() - values.min())
    scaled['New to training set'] = np.where(values['New to training set'].eq(1), 1.0, 0.08)
    cmap = LinearSegmentedColormap.from_list('evidence', ['#F6F6F6', '#C5D6CB', '#7CA3C2'])
    fig, ax = plt.subplots(figsize=(7.2, 3.2))
    fig.subplots_adjust(left=0.255, right=0.91, bottom=0.15, top=0.94)
    for i in range(3):
        for j in range(5):
            v = values.iloc[i, j]
            label = f'{v * 100:.1f}%' if j < 2 else f'{v:.3f}' if j < 4 else 'Yes' if v else 'No'
            z = scaled.iloc[i, j]
            ax.add_patch(Rectangle((j, 2 - i), 1, 1, facecolor=cmap(z), edgecolor='white', linewidth=1.5))
            ax.text(j + 0.5, 2.5 - i, label, ha='center', va='center', fontsize=11, fontweight='bold', color='white' if z > 0.72 else '#343434')
    labels = ['External\nreversal\nrank', 'Disease-gene\ncorrection', 'Target\nsupport', 'Drug-\nlikeness', 'New to\ntraining set']
    for j, label in enumerate(labels):
        ax.text(j + 0.5, 3.15, label, ha='center', va='bottom', fontsize=9)
    for x, w, label, color in [(0, 2, 'Transcriptomic\nevidence', '#F0F2F3'), (2, 1, 'Target', '#F0F2F3'), (3, 2, 'Chemistry', '#F0F2F3')]:
        ax.add_patch(Rectangle((x, 4.25), w, 0.8, fc=color, ec='none'))
        ax.text(x + w / 2, 4.65, label, ha='center', va='center', fontsize=9, fontweight='bold')
    for i, label in enumerate(['PSO-A2 | psoriasis', 'AML-A1 | AML', 'MM-C1 | myeloma']):
        ax.text(-0.16, 2.5 - i, label, ha='right', va='center', fontsize=9, color=CANDIDATE_COLORS[candidates[i]], fontweight='bold')
        ax.add_patch(Rectangle((-0.09, 2 - i), 0.045, 1, fc=CANDIDATE_COLORS[candidates[i]], ec='none', clip_on=False))
    ax.set(xlim=(-0.05, 5.05), ylim=(-0.05, 5.15))
    ax.axis('off')
    ax.text(-0.4, 1.02, 'b', transform=ax.transAxes, fontsize=11, fontweight='bold')
    cax = fig.add_axes([0.93, 0.15, 0.018, 0.45])
    cb = fig.colorbar(plt.cm.ScalarMappable(norm=plt.Normalize(0, 1), cmap=cmap), cax=cax, ticks=[0, 1])
    cb.ax.set_yticklabels(['lower', 'higher'])
    cb.outline.set_visible(False)
    save(fig, 'Figure4b')

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    fig.savefig(FIGURES / (name + '.pdf'), bbox_inches='tight')
    plt.close(fig)
if __name__ == '__main__':
    evidence()
