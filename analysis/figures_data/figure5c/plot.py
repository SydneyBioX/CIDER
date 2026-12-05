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

def draw_patient_shifts(ax: matplotlib.axes.Axes, patient: pd.DataFrame) -> None:
    label_panel(ax, 'c')
    sub = patient.sort_values('mean_score_shift').reset_index(drop=True)
    y = np.arange(len(sub))
    ax.axvline(0, color=COL['dark'], linewidth=0.75, linestyle=(0, (3, 2)))
    ax.barh(y, sub['mean_score_shift'], height=0.7, color='#A0A0A0', zorder=2)
    mean_shift = sub['mean_score_shift'].mean()
    ax.axvline(mean_shift, color='black', linewidth=1.0, linestyle=(0, (2, 2)), zorder=3)
    ax.set_yticks(y, sub['patient_or_subject'])
    ax.tick_params(axis='y', length=0)
    ax.set_xlabel('Disease-score change\nNegative: towards non-lesional')
    ax.set_xlim(min(sub['mean_score_shift'].min() - 0.003, -0.025), 0.0015)
    ax.set_xticks([-0.02, -0.01, 0], ['-0.02', '-0.01', '0'])
    ax.get_xticklabels()[-1].set_fontweight('bold')
    ax.set_axisbelow(True)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.pdf'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    patient = pd.read_csv(DATA / 'patients.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(9.8, 5.6))
    gs = fig.add_gridspec(2, 3, left=0.125, right=0.985, bottom=0.105, top=0.945, wspace=0.72, hspace=0.36)
    draw_patient_shifts(fig.add_subplot(gs[0, 2]), patient)
    save(fig, 'Figure5c')
if __name__ == '__main__':
    main()
