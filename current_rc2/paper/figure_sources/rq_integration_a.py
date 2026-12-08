"""Scientifically approved Figure 5, Phase 3E.1 visual refinement (content unchanged). All changes are local to this entry point.

Run from any working directory:
    python -B /path/to/project/paper/figure_sources/rq_integration_a.py
Optional: --output-dir DIRECTORY.
The unchanged common module provides read-only input checks, exports and geometry
validation. Its alternative-B layout, scientific design register, and all earlier
figures remain untouched. Colors, line styles, typography, labels and coordinates
for the refinement are editable below; no PDF/SVG/PNG is manually edited.
"""
import os
from pathlib import Path
os.environ.setdefault('MPLCONFIGDIR',str(Path(__file__).resolve().parents[2]/'work/matplotlib'))
import rq_integration_common as renderer

# Applied in this Python process only: the shared module on disk is unchanged.
renderer.STYLE.update({
    'height_in':5.40,
    'reported_fill':'#f3f7fa', 'reported_edge':'#7893a4',
    'interpretation_fill':'#f4f7f1', 'interpretation_edge':'#82947b',
    'prospective_fill':'#fbf7ef', 'prospective_edge':'#b6a082',
    'reported_heading':'#355c75', 'interpretation_heading':'#4e6247',
    'prospective_heading':'#7c6137', 'metadata_ink':'#526547',
    'reported_line':'solid', 'interpretation_line':(0,(1.2,1.6)),
    'prospective_line':(0,(4,2)),
    'border_pt':0.65, 'corner_radius_in':0.025, 'box_pad_in':0.012,
    'category_heading_pt':10.0, 'left_width_in':3.12, 'right_width_in':3.00,
    'column_left_in':0.10, 'column_right_in':3.40,
    'epistemic_legend':'Solid blue: findings from the literature; dotted green: author interpretation; dashed amber: prospective evaluation',
})


def box(ax,x,y,width,height,kind):
    style=renderer.STYLE
    panel=renderer.panel(ax,x,y,width,height,style[kind+'_fill'])
    panel.set_edgecolor(style[kind+'_edge'])
    panel.set_linestyle(style[kind+'_line'])
    panel.set_linewidth(style['border_pt'])
    panel.set_boxstyle('round,pad='+str(style['box_pad_in'])+',rounding_size='+str(style['corner_radius_in']))
    return panel


def refined_alternative_a(ax,data):
    text=renderer.words;style=renderer.STYLE
    left=style['column_left_in'];right=style['column_right_in']
    left_width=style['left_width_in'];right_width=style['right_width_in'];inset=0.13
    # Columns share their top and bottom bounds; widths accommodate label lengths.
    # No connector or arrow
    # joins the rows. The RQ labels, not spatial alignment, name analytical roles.
    text(ax,left,5.28,'Complementary evidence, shared assessment questions',style['title_pt'],True)
    text(ax,left,5.02,'FINDINGS FROM THE LITERATURE',style['category_heading_pt'],True,color=style['reported_heading'])
    text(ax,right,5.02,"AUTHORS' INTERPRETATION",style['category_heading_pt'],True,color=style['interpretation_heading'])

    for i,lens in enumerate(data['lenses']):
        y=4.10-i*.78
        box(ax,left,y,left_width,.68,'reported')
        text(ax,left+inset,y+.565,lens['rq']+'  '+lens['title'],style['heading_pt'],True)
        body=list(lens['body'])
        if lens['rq']=='RQ4':
            # Detailed frequencies remain in S4/S5; scientific input checks remain unchanged.
            body[1]='Reported mechanisms and their premises'
        text(ax,left+inset,y+.36,'\n'.join(body),style['body_pt'])

    for i,question in enumerate(data['joint_questions']):
        y=3.84-i*1.04
        box(ax,right,y,right_width,.94,'interpretation')
        text(ax,right+inset,y+.82,question['title'],style['heading_pt'],True)
        text(ax,right+inset,y+.61,'Perspectives: '+', '.join(question['rqs']),style['small_pt'],color=style['metadata_ink'])
        text(ax,right+inset,y+.40,'\n'.join(question['body']),style['body_pt'])
    text(ax,left,1.59,'These questions support interpretation across complementary evidence dimensions.',style['small_pt'])

    text(ax,left,1.28,'RQ5  Literature-informed opportunities',style['heading_pt'],True)
    box(ax,left,.73,left_width,.34,'reported')
    box(ax,right,.73,right_width,.34,'interpretation')
    text(ax,left+inset,.965,'Source-explicit candidates',style['body_pt'],True,color=style['reported_heading'])
    text(ax,right+inset,.965,'Author-derived candidates',style['body_pt'],True,color=style['interpretation_heading'])

    # Prospective evaluation remains a distinct layer, with the approved warning.
    box(ax,left,.10,right+right_width-left,.52,'prospective')
    text(ax,left+inset,.53,'PROSPECTIVE: INDEPENDENT EVALUATION',style['category_heading_pt'],True,color=style['prospective_heading'])
    text(ax,left+inset,.31,'Expressibility does not establish implementation or effectiveness.',style['body_pt'])



# Caption synchronization is opt-in and limited to this figure's LaTeX metadata.
CAPTION = "Complementary perspectives across RQ1--RQ5: findings from the literature (solid blue), authors' interpretation (dotted green), and prospective evaluation (dashed amber). Connections are analytical, not causal; model-level opportunities require independent evaluation."


def update_caption():
    import re
    path=renderer.ROOT/'paper/sections/06_cross_rq_synthesis.tex'
    source=path.read_text()
    pattern=r"(\\includegraphics\[width=\\linewidth\]\{figures/phase3d/rq_integration_a.pdf\}\n)\\caption\{.*?\}\n(\\Description\{.*?\})(?=\n\\label\{fig:rq-integration\})"
    def replace(match):
        description=match.group(2).replace('Four reported-evidence perspectives','Four source-grounded finding perspectives').replace('Solid blue panels denote reported evidence','Solid blue panels denote source-grounded findings').replace('with 18 source-explicit candidates in blue and 29 author-derived candidates in dotted green','with source-explicit candidates in blue and author-derived candidates in dotted green')
        return match.group(1)+'\\caption{'+CAPTION+'}\n'+description
    revised,count=re.subn(pattern,replace,source,count=1,flags=re.S)
    if count!=1:
        raise RuntimeError('Expected exactly one integration-figure caption')
    if revised!=source:
        path.write_text(revised)

if __name__=='__main__':
    import sys
    if '--update-caption' in sys.argv:
        update_caption()
        sys.argv.remove('--update-caption')
    renderer.alternative_a=refined_alternative_a
    renderer.render('a',__file__)
