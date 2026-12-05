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

def label_panel(ax: matplotlib.axes.Axes, label: str) -> None:
    ax.text(-0.16, 1.08, label, transform=ax.transAxes, fontsize=12, fontweight='bold', va='top', ha='left')

def draw_patient_alignment(ax, alignment, patients):
    label_panel(ax, 'e')
    order = ['Hyperproliferation', 'IFN/JAK-STAT', 'Inflammatory keratinocyte', 'NFkB/TNF stress']
    columns = patients.sort_values('mean_score_shift', ascending=False)['patient_or_subject'].astype(str).tolist()
    table = alignment.pivot(index='module', columns='patient', values='reversal_alignment').reindex(index=order, columns=columns)
    cmap = LinearSegmentedColormap.from_list('alignment', ['#991B1B', '#FFFFFF', '#1E3A8A'])
    cmap.set_bad('#D7D7D7')
    im = ax.imshow(table.to_numpy(), aspect='auto', cmap=cmap, vmin=-1, vmax=1)
    ax.set_xticks(range(len(columns)), columns, rotation=90, fontsize=7)
    ax.set_yticks(range(4), ['Hyperproliferation', 'IFN/JAK-STAT', 'Inflammatory\nkeratinocyte', 'NFkB/TNF stress'], fontsize=7)
    ax.set_xlabel('Patient or visit')
    ax.tick_params(length=0)
    for spine in ax.spines.values():
        spine.set_visible(False)
    cax = ax.inset_axes([0, -0.49, 0.6, 0.055])
    cb = ax.figure.colorbar(im, cax=cax, orientation='horizontal', ticks=[-1, 0, 1])
    cb.set_label('Reversal alignment', fontsize=8, labelpad=1)
    cb.ax.tick_params(labelsize=7, length=2)
    cb.outline.set_visible(False)
    ax.legend(handles=[Patch(facecolor='#D7D7D7', label='No paired\nreference')], loc='upper left', bbox_to_anchor=(0.64, -0.43), frameon=False, fontsize=7, handlelength=0.8, borderaxespad=0)

def save(fig, name):
    fig.savefig(FIGURES / (name + '.pdf'), dpi=600, bbox_inches='tight')
    plt.close(fig)

def main():
    alignment = pd.read_csv(DATA / 'patient_alignment.csv', float_precision='round_trip')
    patient = pd.read_csv(DATA / 'patients.csv', float_precision='round_trip')
    fig = plt.figure(figsize=(9.8, 5.6))
    gs = fig.add_gridspec(2, 3, left=0.125, right=0.985, bottom=0.105, top=0.945, wspace=0.72, hspace=0.36)
    draw_patient_alignment(fig.add_subplot(gs[1, 1]), alignment, patient)
    save(fig, 'Figure5e')
if __name__ == '__main__':
    main()
