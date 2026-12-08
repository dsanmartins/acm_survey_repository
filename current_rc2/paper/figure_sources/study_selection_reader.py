"""Reproduce the reader-facing selection diagram from documented aggregate counts.
Does not rerun searches or alter eligibility decisions. The original approved
selection figure remains separately in figures/study_selection.pdf.
Usage: python figure_sources/study_selection_reader.py
"""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'figures' / 'study_selection_reader.pdf'

fig, ax = plt.subplots(figsize=(8.8, 6.0))
ax.set_xlim(0, 10.2)
ax.set_ylim(0, 10.1)
ax.axis('off')

ink='#263746'; border='#56788a'; muted='#f4f7f9'; secondary='#f8f8f8'

def node(x,y,w,h,caption,kind='main',fontsize=11):
    rect=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.12,rounding_size=0.08',
                        facecolor=(muted if kind=='main' else secondary),
                        edgecolor=(border if kind=='main' else '#828282'),linewidth=1.0)
    ax.add_patch(rect)
    ax.text(x+w/2,y+h/2,caption,ha='center',va='center',fontsize=fontsize,color=ink,
            linespacing=1.25,weight='medium')

def arrow(x1,y1,x2,y2):
    ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',mutation_scale=11,
                                 linewidth=1.05,color=border,shrinkA=3,shrinkB=3))

x=0.7; w=5.7; h=0.88
ys=[8.95,7.32,5.69,4.06,2.43,0.80]
labels=[
 'Database searches · Scopus and Web of Science\n549 retrieved occurrences',
 'Deduplication and overlap removal\n343 unique candidate records',
 'Title-and-abstract screening\n343 candidate records',
 'Full-text eligibility considered\n256 records',
 'Full texts scientifically assessed\n253 records',
 'Publications selected for review\n243 records',
]
for y,lab in zip(ys,labels):node(x,y,w,h,lab)
for i in range(5):arrow(x+w/2,ys[i],x+w/2,ys[i+1]+h)
# branches from screening and full-text decisions
bx=7.0; bw=2.55; bh=.76
branches=[(ys[2], '87 records excluded\nat abstract screening'),
          (ys[3], '3 not assessed\n(retrieval or identity)'),
          (ys[4], '10 excluded after\nfull-text assessment')]
for y,lab in branches:
    node(bx,y+0.05,bw,bh,lab,'other',fontsize=9.6)
    arrow(x+w,y+h/2,bx,y+.05+bh/2)
fig.subplots_adjust(left=.03,right=.97,bottom=.035,top=.98)
fig.savefig(OUT,format='pdf',bbox_inches='tight',pad_inches=.08,metadata={'Title':'Quantum software review study selection','Author':'QCC authors'})
plt.close(fig)
print(OUT)
