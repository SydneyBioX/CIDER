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

def genes():
    data = pd.read_csv(DATA / 'psoriasis_gene_response.csv', float_precision='round_trip')
    matrix = data[['disease_display_row_scaled', 'drug_display_row_scaled']].to_numpy().T
    opposite = matrix[0] * matrix[1] < 0
    assert len(data) == 30 and int(opposite.sum()) == 24
    assert np.allclose(np.max(np.abs(matrix), axis=1), 1)
    fig = plt.figure(figsize=(7.2, 2.0))
    ax = fig.add_axes([0.24, 0.4, 0.65, 0.37])
    cmap = LinearSegmentedColormap.from_list('response', ['#2166AC', '#FFFFFF', '#B2182B'], N=257)
    im = ax.imshow(matrix, aspect='auto', cmap=cmap, vmin=-1, vmax=1)
    ax.set_yticks([0, 1], ['Disease signature', 'PSO-A2 predicted\nperturbation'])
    labels = [symbol if reversed_direction else symbol + '*' for symbol, reversed_direction in zip(data['symbol'], opposite)]
    ax.set_xticks(range(30), labels, rotation=65, ha='right', fontsize=8)
    ax.tick_params(length=0)
    n_up = int((matrix[0] > 0).sum())
    ax.axvline(n_up - 0.5, color='#777777', lw=0.65)
    ax.axhline(0.5, color='white', lw=1)
    ax.text((n_up - 1) / 2, -0.7, 'disease-up genes', ha='center', fontsize=9)
    ax.text((n_up + len(data) - 1) / 2, -0.7, 'disease-down genes', ha='center', fontsize=9)
    for spine in ax.spines.values():
        spine.set_visible(False)
    cax = fig.add_axes([0.925, 0.4, 0.018, 0.37])
    cb = fig.colorbar(im, cax=cax, ticks=[-1, 0, 1])
    cb.ax.tick_params(labelsize=8)
    cb.ax.set_title('Row-scaled\nsignature', fontsize=8, pad=8)
    cb.outline.set_visible(False)
    fig.text(0.025, 0.94, 'c', fontsize=12, fontweight='bold')
    save(fig, 'Figure4c')

def save(fig, name):
    fig.savefig(FIGURES / (name + '.png'), dpi=600, bbox_inches='tight')
    plt.close(fig)
if __name__ == '__main__':
    genes()
