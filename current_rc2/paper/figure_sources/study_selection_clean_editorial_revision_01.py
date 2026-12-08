#!/usr/bin/env python3
"""Compact editorial Figure 1; no search, selection or classification decisions.

Run from the public repository:
  python current_rc2/paper/figure_sources/study_selection_clean_editorial_revision_01.py
Requires requirements-figures.txt. Original RC2 assets and generators are retained.
All coordinates, fonts, colors and line styles below are editable Python settings.
"""
from pathlib import Path
import argparse
import csv
import hashlib
import json
import os
from collections import Counter

os.environ.setdefault('MPLCONFIGDIR', '/tmp/qcc-matplotlib-editorial-01')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch

ROOT = Path(__file__).resolve().parents[3]
STEM = 'study_selection_clean_editorial_revision_01'
STYLE = dict(width=8.6, height=4.8, font='DejaVu Sans', fontsize=11.0,
             heading_size=11.0, stage_size=10.0, ink='#263746',
             border='#56788a', fill='#f4f7f9', side_fill='#fafafa',
             line_width=0.85, arrow_size=10, dpi=200)
INPUTS = ('data/selection/search_runs_8.csv', 'data/selection/candidates_343.csv',
          'data/selection/primary_duplicate_occurrences_188.csv',
          'data/selection/supplementary_s4_occurrences_41.csv',
          'data/selection/stage_summary.csv')


def rows(name):
    with (ROOT / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def validated_counts():
    """Read approved public projections; fail closed on any accounting change."""
    runs = rows(INPUTS[0]); candidates = rows(INPUTS[1]); s4 = rows(INPUTS[3])
    summary = {r['stage']: int(r['count']) for r in rows(INPUTS[4])}
    p = sum(int(r['raw_occurrences']) for r in runs if r['stage'] == 'PRIMARY')
    s = sum(int(r['raw_occurrences']) for r in runs if r['stage'] != 'PRIMARY')
    counts = dict(primary=p, primary_duplicates=len(rows(INPUTS[2])),
                  supplementary=s, s4_unique=len({r['s4_publication_id'] for r in s4}),
                  candidates=len(candidates),
                  excluded_ta=sum(r['final_selection_stage']=='EXCLUDED_TITLE_ABSTRACT' for r in candidates),
                  full_text=sum(r['full_text_input']=='YES' for r in candidates),
                  assessed=sum(r['full_text_access_status']=='AVAILABLE' for r in candidates),
                  excluded_ft=sum(r['final_selection_stage']=='EXCLUDED_FULL_TEXT' for r in candidates),
                  selected=sum(r['final_selection_stage']=='SELECTED' for r in candidates),
                  not_found=summary['Not found at full-text stage'],
                  identity=summary['Bibliographic identity issue'])
    counts.update(primary_unique=p-counts['primary_duplicates'],
                  s4_duplicates=s-counts['s4_unique'],
                  s4_overlap=summary['S4 overlap with primary candidates'],
                  s4_additions=summary['S4 new candidates'])
    counts['total']=p+s
    counts['removed']=counts['total']-counts['candidates']
    expected = dict(primary=508, primary_duplicates=188, supplementary=41,
                    s4_unique=26, candidates=343, excluded_ta=87, full_text=256,
                    assessed=253, excluded_ft=10, selected=243, not_found=2,
                    identity=1, primary_unique=320, s4_duplicates=15,
                    s4_overlap=3, s4_additions=23, total=549, removed=206)
    assert counts == expected, ('APPROVED_COUNTS_CHANGED', counts)
    assert counts['primary_unique'] + counts['s4_additions'] == counts['candidates']
    assert counts['s4_unique'] - counts['s4_overlap'] == counts['s4_additions']
    assert counts['candidates'] - counts['excluded_ta'] == counts['full_text']
    assert counts['full_text'] - counts['not_found'] - counts['identity'] == counts['assessed']
    assert counts['assessed'] - counts['excluded_ft'] == counts['selected']
    assert Counter(r['final_selection_stage'] for r in candidates)['NO_SCIENTIFIC_FT_DECISION'] == 3
    return counts


def generate(output_dir):
    c = validated_counts()
    plt.rcParams.update({'font.family':STYLE['font'], 'font.size':STYLE['fontsize'],
                         'pdf.fonttype':42, 'ps.fonttype':42,
                         'svg.hashsalt':'qcc-selection-editorial-revision-01'})
    fig = plt.figure(figsize=(STYLE['width'], STYLE['height']))
    ax = fig.add_axes([0, 0, 1, 1]); ax.set_xlim(0, 8.6); ax.set_ylim(0, 4.8); ax.axis('off')
    text_artists=[]
    def box(x,y,w,h,text,side=False):
        ax.add_patch(FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.025,rounding_size=0.04',
                     facecolor=STYLE['side_fill'] if side else STYLE['fill'],
                     edgecolor=STYLE['border'],linewidth=STYLE['line_width']))
        t=ax.text(x+w/2,y+h/2,text,ha='center',va='center',color=STYLE['ink'],
                  linespacing=1.1,fontsize=STYLE['fontsize'])
        text_artists.append((t,(x,y,w,h)))
    def arrow(x1,y1,x2,y2):
        ax.add_patch(FancyArrowPatch((x1,y1),(x2,y2),arrowstyle='-|>',
                     mutation_scale=STYLE['arrow_size'],linewidth=STYLE['line_width'],
                     color=STYLE['border'],shrinkA=2,shrinkB=2))
    def stage(y,text):
        ax.text(.57,y,text,ha='center',va='center',fontsize=STYLE['stage_size'],color=STYLE['ink'])
    box(1.25,3.83,3.25,.82,
        f"Primary database searches\n{c['primary']} database entries\n{c['primary_duplicates']} duplicate entries\n{c['primary_unique']} retained unique records")
    box(4.85,3.83,3.55,.82,
        f"Supplementary search\n{c['supplementary']} entries; {c['s4_duplicates']} duplicates; {c['s4_unique']} unique\n{c['s4_overlap']} primary overlaps; {c['s4_additions']} additions")
    box(1.25,3.10,7.15,.45,
        f"{c['candidates']} unique candidate records\n{c['total']} database entries; {c['removed']} duplicates/overlaps removed")
    arrow(2.875,3.83,2.875,3.55);arrow(6.625,3.83,6.625,3.55)
    stage(3.95,'Identification')
    box(1.25,2.36,4.25,.55,
        f"Title-and-abstract screening: {c['candidates']}\n{c['full_text']} proceeded to full-text review")
    box(6.05,2.36,2.35,.55,f"Excluded: {c['excluded_ta']}\nScreening decisions",True)
    stage(2.635,'Screening')
    # A central trunk joins each main assessment stage; side arrows denote removals.
    arrow(3.375,3.10,3.375,2.91)
    box(1.25,1.62,4.25,.55,
        f"Full-text records considered: {c['full_text']}\nRetrieval and identity checked")
    box(6.05,1.56,2.35,.67,
        f"Retrieval / identity\n{c['not_found']} not found\n{c['identity']} bibliographic issue\nNo eligibility decision",True)
    box(1.25,.88,4.25,.55,
        f"Scientific eligibility decisions: {c['assessed']}\n{c['assessed']} assessable full texts")
    box(6.05,.88,2.35,.55,f"Excluded: {c['excluded_ft']}\nFull-text criteria applied",True)
    stage(1.525,'Full-text\neligibility')
    box(1.25,.16,4.25,.45,
        f"{c['selected']} selected publications\nIncluded after full-text assessment")
    stage(.385,'Included')
    for high,low in [(2.36,2.17),(1.62,1.43),(.88,.61)]:
        arrow(3.375,high,3.375,low)
    for y in [2.635,1.895,1.155]:
        arrow(5.5,y,6.05,y)
    fig.canvas.draw()
    renderer=fig.canvas.get_renderer()
    for t,(x,y,w,h) in text_artists:
        bounds=t.get_window_extent(renderer).transformed(ax.transData.inverted())
        assert bounds.x0>=x and bounds.x1<=x+w and bounds.y0>=y and bounds.y1<=y+h, ('TEXT_OVERFLOW',t.get_text(),bounds)
    output_dir.mkdir(parents=True,exist_ok=True)
    for fmt in ('pdf','svg','png'):
        metadata=({'Creator':'QCC editable Python Figure 1','CreationDate':None,'ModDate':None}
                  if fmt=='pdf' else {'Date':None} if fmt=='svg' else {'Software':'QCC editable Python Figure 1'})
        fig.savefig(output_dir/f'{STEM}.{fmt}',dpi=STYLE['dpi'],metadata=metadata)
    plt.close(fig)
    digest=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
    provenance={'purpose':'Editorial layout only; approved RC2 figure retained separately',
                'counts':c,'style':STYLE,'generator_sha256':digest(Path(__file__)),
                'inputs':{p:digest(ROOT/p) for p in INPUTS},
                'outputs':{f'{STEM}.{ext}':digest(output_dir/f'{STEM}.{ext}') for ext in ('pdf','svg','png')},
                'matplotlib':matplotlib.__version__}
    (output_dir/f'{STEM}.provenance.json').write_text(json.dumps(provenance,indent=2,sort_keys=True)+'\n')
    print(json.dumps({'status':'PASS','counts':c,'output_dir':str(output_dir)}))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output-dir',type=Path,default=ROOT/'current_rc2/paper/figures')
    generate(parser.parse_args().output_dir)
