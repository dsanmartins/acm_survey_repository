#!/usr/bin/env python3
"""Generate verified RQ2 matrices and a BLOCKED/preliminary two-facet preview.

Standalone: python paper/figures/fig03_rq2_master.py
Never replaces rq2_bubble or modifies the main manuscript. Edit STYLE only for
presentation; canonical labels and scientific relations come from the loader.
"""
from pathlib import Path
import argparse,copy,json,sys,textwrap,subprocess,os
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'src'))
from qcc.rq2_master_data import ROOT,BASE,generate,read,sha,verify_sources
from qcc.figure_utils import plotting,export
STYLE=dict(formats=['pdf','svg','png'],width=430.00462/72.27,height=7.25,
    font_family='DejaVu Sans',dpi=300,padding=0,bbox_inches=None,
    font_sizes=dict(base=8.2,category=8.2,header=9,number=8,small=7.8),
    colors=dict(bubble='#2B728E',outline='#164E63',ink='#1E293B',band='#ECF3F6',grid='#CBD5E1',unknown='#64748B'),
    margins=dict(left=4,right=4,top=72,bottom=62),label_width=162,
    mode_column_width=29,level_column_width=27,union_width=23,panel_gap=7,
    line_height=1.12,wrap_characters=30,area_per_publication=1.8,
    border_width=.5,grid_width=.4,legend_counts=[1,10,30,53])

def render(style,out):
    plt,mpl=plotting(style);colors=style['colors'];fs=style['font_sizes']
    matrices={p:read(ROOT/BASE/n) for p,n in [('mode','rq2_technique_analysis_mode_matrix.csv'),('level','rq2_technique_test_level_matrix.csv')]}
    margins=read(ROOT/BASE/'rq2_marginal_counts.csv')
    w,h=style['width']*72,style['height']*72
    fig=plt.figure(figsize=(style['width'],style['height']));ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,w),ylim=(0,h));ax.axis('off')
    top=h-style['margins']['top'];bottom=style['margins']['bottom'];rowheight=(top-bottom)/15
    x0=style['label_width'];mw=style['mode_column_width'];lw=style['level_column_width'];uw=style['union_width']
    mx=[x0+(i+.5)*mw for i in range(4)];mu=x0+4*mw+uw/2
    x1=x0+4*mw+uw+style['panel_gap'];lx=[x1+(i+.5)*lw for i in range(3)];lu=x1+3*lw+uw/2
    assert lu+uw/2<w-style['margins']['right'], 'STYLE_WIDTH_EXCEEDS_CANVAS'
    alltext=[];familytext=[]
    def text(x,y,label,**kwargs):
        t=ax.text(x,y,label,color=colors['ink'],fontsize=fs['base'],**kwargs);alltext.append(t);return t
    text(4,top+43,'Technique family',weight='bold',va='center')
    text((mx[0]+mx[-1])/2,top+52,'Analysis mode',ha='center',weight='bold')
    text((lx[0]+lx[-1])/2,top+52,'Test level',ha='center',weight='bold')
    for x,label in zip(mx,['Static','Dynamic','Hybrid','Formal']):text(x,top+6,label,rotation=45,ha='left',va='bottom')
    for x,label in zip(lx,['Unit','Integration','System']):text(x,top+6,label,rotation=45,ha='left',va='bottom')
    for x in [mu,lu]:text(x,top+5,'Union',rotation=90,ha='center',va='bottom')
    for i,row in enumerate(matrices['mode']):
        y=top-(i+.5)*rowheight
        if i%2==0:ax.add_patch(plt.Rectangle((0,y-rowheight/2),w,rowheight,facecolor=colors['band'],edgecolor='none'))
        familytext.append(text(4,y,textwrap.fill(row['family_label'],style['wrap_characters'],break_long_words=False,break_on_hyphens=False),ha='left',va='center',linespacing=style['line_height']))
        for x,label in zip(mx,['Static','Dynamic','Hybrid','Formal']):
            n=int(row[label])
            if n:
                ax.scatter(x-4,y,s=n*style['area_per_publication'],facecolor=colors['bubble'],edgecolor=colors['outline'],linewidth=style['border_width'],zorder=3)
                text(x+4,y,str(n),ha='left',va='center')
            else:text(x,y,'0',ha='center',va='center',alpha=.65)
        for x in lx:text(x,y,'NM',ha='center',va='center',alpha=.8)
        union=next(m['joint_union_publications'] for m in margins if m['facet']=='mode' and m['margin']=='row' and m['category_id']==row['family_id'])
        text(mu,y,union,ha='center',va='center',weight='bold');text(lu,y,'NM',ha='center',va='center')
    for x in mx+lx:ax.plot([x,x],[bottom,top],lw=style['grid_width'],color=colors['grid'],zorder=0)
    for x in [x0+4*mw,x1-3,x1+3*lw]:ax.plot([x,x],[bottom-18,top],lw=style['border_width'],color=colors['grid'])
    ax.plot([0,w],[bottom,bottom],lw=style['border_width'],color=colors['outline'])
    text(4,bottom-13,'Distinct publication union',ha='left',va='center',weight='bold')
    for x,label in zip(mx,['Static','Dynamic','Hybrid','Formal']):
        n=next(m['joint_union_publications'] for m in margins if m['facet']=='mode' and m['margin']=='column' and m['label']==label)
        text(x,bottom-13,n,ha='center',va='center',weight='bold')
    text(mu,bottom-13,'161',ha='center',va='center',weight='bold')
    for x in lx+[lu]:text(x,bottom-13,'NM',ha='center',va='center')
    text(4,29,'Bubble area: publication count',ha='left',va='center')
    for x,n in zip([190,230,270,310],style['legend_counts']):
        ax.scatter(x,29,s=n*style['area_per_publication'],facecolor=colors['bubble'],edgecolor=colors['outline'],lw=style['border_width'])
        text(x+8,29,str(n),va='center',ha='left')
    text(4,8,'PRELIMINARY · NM = joint link not mapped; manuscript integration blocked.',ha='left',va='center')
    fig.canvas.draw();renderer=fig.canvas.get_renderer();px_per_pt=fig.dpi/72
    issues=[]
    for i,t in enumerate(familytext):
        b=t.get_window_extent(renderer)
        if b.height>rowheight*px_per_pt or b.x1>x0*px_per_pt:issues.append('family text exceeds row/label panel: '+str(i))
    for t in alltext:
        b=t.get_window_extent(renderer)
        if b.x0<-.5 or b.y0<-.5 or b.x1>fig.bbox.width+.5 or b.y1>fig.bbox.height+.5:issues.append('canvas clipping: '+t.get_text())
    assert not issues,issues
    inputs=[BASE+'/'+n for n in ['rq2_technique_analysis_mode_matrix.csv','rq2_technique_test_level_matrix.csv','rq2_marginal_counts.csv','rq2_publication_support_by_cell.csv','validation.json','manifest.json']]+['src/qcc/rq2_master_data.py']
    hashes=export(fig,'rq2_master_PRELIMINARY',out,style,inputs,'paper/figures/fig03_rq2_master.py',dict(status='BLOCKED',publication_ready=False,minimum_radius_exception=False,area_scale_points_squared_per_publication=style['area_per_publication'],all_positive_counts_labeled=True,layout_checks=dict(family_labels_within_rows=True,canvas_clipping=False),actual_acmart_textwidth_pt=430.00462))
    plt.close(fig);return hashes

def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('--output-dir',type=Path,default=ROOT/BASE);p.add_argument('--compile-preview',action='store_true');args=p.parse_args()
    generate();render(copy.deepcopy(STYLE),args.output_dir);verify_sources()
    if args.compile_preview:
        for _ in range(3):
            run=subprocess.run(['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory=build','rq2_master_preview.tex'],cwd=ROOT/'paper',capture_output=True,text=True,env=dict(os.environ,SOURCE_DATE_EPOCH='0',FORCE_SOURCE_DATE='1'))
            (ROOT/BASE/'preview_compile.log').write_text(run.stdout+run.stderr)
            assert run.returncode==0, 'PREVIEW_COMPILE_FAILED'
        log=(ROOT/'paper/build/rq2_master_preview.log').read_text()
        issues=[line for line in log.splitlines() if any(key in line for key in ['Overfull','Underfull','undefined','Float too large','Rerun to get','Label(s) may have changed'])]
        assert not issues, issues
    print('PRELIMINARY generated; scientific publication/integration BLOCKED: no same-item family–test-level relations.')
if __name__=='__main__':main()
