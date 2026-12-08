"""Editable Phase 3D figure renderer. Read-only scientific inputs; local exports only."""
from pathlib import Path
import argparse,csv,hashlib,json,os,sys
ROOT=Path(__file__).resolve().parents[2]
os.environ.setdefault('MPLCONFIGDIR',str(ROOT/'.cache/matplotlib_phase3d'))
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from matplotlib import font_manager

STYLE={'width_in':6.5,'height_in':4.95,'dpi':300,'font':'DejaVu Sans','body_pt':9.9,'heading_pt':10.7,'title_pt':11.5,'small_pt':9.9,'ink':'#203648','blue':'#edf5fa','line':'#7294aa','amber':'#fff3df','amber_line':'#b77b25','gray':'#f1f3f5','interpretation':'#f0f5ef','margin_in':0.1,'stroke_pt':0.8}
TEXT=[]
def digest(p):return hashlib.sha256(Path(p).read_bytes()).hexdigest()
def words(ax,x,y,text,size=None,bold=False,color=None,ha='left'):
 t=ax.text(x,y,text,fontsize=size or STYLE['body_pt'],fontweight='bold' if bold else 'normal',color=color or STYLE['ink'],ha=ha,va='top',linespacing=1.25,clip_on=False)
 TEXT.append(t);return t

def panel(ax,x,y,w,h,face=None,dashed=False):
 p=FancyBboxPatch((x,y),w,h,boxstyle='round,pad=0.015,rounding_size=0.045',facecolor=face or STYLE['blue'],edgecolor=STYLE['amber_line'] if dashed else STYLE['line'],linewidth=STYLE['stroke_pt'],linestyle=(0,(4,2)) if dashed else 'solid')
 ax.add_patch(p);return p

def read_data():
 path=ROOT/'data/manuscript/phase3d_integration_design.json';d=json.loads(path.read_text())
 with (ROOT/'results/consolidated/v1/coverage.csv').open(newline='') as f:cov={r['rq']:r for r in csv.DictReader(f)}
 for r in d['lenses']:
  assert int(cov[r['rq']]['items'])==r['items'] and int(cov[r['rq']]['evidence_groups'])==r['groups']
 with (ROOT/'results/consolidated/v1/category_support.csv').open(newline='') as f:cats={(r['rq'],r['axis'],r['category_name']):int(r['unique_items']) for r in csv.DictReader(f)}
 assert cats['RQ4','checkability_status','NR']==100
 assert cats['RQ5','candidate_provenance','SOURCE_EXPLICIT']==d['rq5']['source_explicit']==18
 assert cats['RQ5','candidate_provenance','REVIEWER_DERIVED']==d['rq5']['author_derived']==29
 assert int(cov['RQ5']['items'])==d['rq5']['items']==47
 return d,path

def alternative_a(ax,d):
 words(ax,.1,4.86,'Complementary evidence, shared assessment questions',STYLE['title_pt'],True)
 words(ax,.1,4.57,'SOURCE-SCOPED DESCRIPTIONS',STYLE['small_pt'],True)
 words(ax,3.45,4.57,'CROSS-RQ INTERPRETATION',STYLE['small_pt'],True)
 for i,r in enumerate(d['lenses']):
  y=3.72-i*.72;panel(ax,.1,y,3.13,.65)
  words(ax,.2,y+.56,r['rq']+'  '+r['title'],STYLE['heading_pt'],True)
  words(ax,.2,y+.37,'\n'.join(r['body']),STYLE['body_pt'])
 # Quantities are validated as provenance; they are not visual frequency encodings.
 for i,r in enumerate(d['joint_questions']):
  y=3.43-i*.98;panel(ax,3.45,y,2.94,.94,STYLE['interpretation'])
  words(ax,3.56,y+.84,r['title'],STYLE['heading_pt'],True)
  words(ax,3.56,y+.63,' + '.join(r['rqs']),STYLE['small_pt'],True)
  words(ax,3.56,y+.41,'\n'.join(r['body']),STYLE['body_pt'])
 words(ax,.1,.93,'RQ5  Model-level opportunities (47 candidates)',STYLE['heading_pt'],True)
 panel(ax,.1,.36,3.03,.39)
 panel(ax,3.35,.36,3.03,.39,STYLE['amber'],True)
 words(ax,.21,.65,'18 source-explicit candidates',STYLE['body_pt'],True)
 words(ax,3.46,.65,'29 author-derived candidates',STYLE['body_pt'],True)
 words(ax,.1,.25,'Expressibility, implementation, and independent evaluation are distinct.',STYLE['body_pt'])
 # A separate note prevents the group labels from being read as pairings.
 words(ax,3.45,1.32,'RQ labels mark analytical contributions,\nnot item matches or causal relations.',STYLE['small_pt'])

def alternative_b(ax,d):
 words(ax,.1,4.86,'Reading one publication through five evidence lenses',STYLE['title_pt'],True)
 words(ax,.1,4.57,'Two different targets within one publication (LC0110)',STYLE['body_pt'])
 panel(ax,.1,1.92,2.13,2.32)
 words(ax,.22,4.09,'RQ1  Reported defect',STYLE['heading_pt'],True)
 words(ax,.22,3.77,'Compiler / software stack\nIncorrect commutation\nanalysis',STYLE['body_pt'])
 words(ax,.22,3.03,'Source report:\nTable III, bug 1',STYLE['body_pt'])
 words(ax,.22,2.48,'A defect-to-assessment link\nis not established by this\nsource-scoped comparison.',STYLE['small_pt'])
 panel(ax,2.46,1.92,3.92,2.32,STYLE['interpretation'])
 words(ax,2.58,4.09,'Reported simulator assessment',STYLE['heading_pt'],True)
 words(ax,2.58,3.77,'RQ3  Outcome categories and distribution vectors',STYLE['body_pt'])
 words(ax,2.58,3.39,"RQ4  Goodness-of-fit to a reference distribution\n          under the test's assumptions",STYLE['body_pt'])
 words(ax,2.58,2.89,'RQ2  Chi-square test; 1,024 sampled outcomes\n          Rejection threshold p < 0.01',STYLE['body_pt'])
 words(ax,2.58,2.36,'Reject / fail to reject does not establish\ngeneral simulator correctness.',STYLE['body_pt'],True)
 words(ax,.1,1.72,'Same-publication co-occurrence is not an established defect-to-test link.',STYLE['body_pt'],True)
 words(ax,.1,1.32,'RQ5  Prospective model-level evaluation',STYLE['heading_pt'],True)
 panel(ax,.1,.35,6.28,.8,STYLE['amber'],True)
 words(ax,.22,1.03,'Specify semantics and required observations; implement the proposed check;\nevaluate it using independently justified reference judgments and faults.',STYLE['body_pt'])
 words(ax,.22,.59,'Author interpretation: no new checker or observed verdict.',STYLE['small_pt'])
 words(ax,.1,.21,'Solid: source-scoped records and limits. Dashed: prospective evaluation.',STYLE['small_pt'])

def render(kind,entry):
 global TEXT
 TEXT=[];d,path=read_data()
 ap=argparse.ArgumentParser();ap.add_argument('--output-dir',type=Path,default=ROOT/'paper/figures/phase3d');args=ap.parse_args()
 out=args.output_dir.resolve();out.mkdir(parents=True,exist_ok=True)
 plt.rcParams.update({'font.family':STYLE['font'],'pdf.fonttype':42,'svg.fonttype':'none','svg.hashsalt':'QCC_PHASE3D_'+kind,'axes.unicode_minus':False})
 fig=plt.figure(figsize=(STYLE['width_in'],STYLE['height_in']));ax=fig.add_axes([0,0,1,1]);ax.set_xlim(0,STYLE['width_in']);ax.set_ylim(0,STYLE['height_in']);ax.axis('off')
 (alternative_a if kind=='a' else alternative_b)(ax,d)
 fig.canvas.draw();renderer=fig.canvas.get_renderer();bounds=fig.bbox
 extents=[t.get_window_extent(renderer) for t in TEXT]
 for i,b in enumerate(extents):
  assert b.x0>=0 and b.y0>=0 and b.x1<=bounds.x1 and b.y1<=bounds.y1,('TEXT_OUTSIDE_CANVAS',i,TEXT[i].get_text())
 for t,b in zip(TEXT,extents):
  anchor=ax.transData.transform(t.get_position())
  for patch in ax.patches:
   box=patch.get_window_extent(renderer)
   if box.contains(*anchor):
    assert b.x0>=box.x0+0.5 and b.x1<=box.x1-0.5 and b.y0>=box.y0+0.5 and b.y1<=box.y1-0.5,('TEXT_OUTSIDE_PANEL',t.get_text())
 for i,a in enumerate(extents):
  for j,b in enumerate(extents[:i]):
   dx=min(a.x1,b.x1)-max(a.x0,b.x0);dy=min(a.y1,b.y1)-max(a.y0,b.y0)
   assert not(dx>0.5 and dy>0.5),('TEXT_OVERLAP',i,j,TEXT[i].get_text(),TEXT[j].get_text())
 stem=out/('rq_integration_'+kind)
 fig.savefig(stem.with_suffix('.pdf'),metadata={'Creator':'QCC Phase 3D Python renderer','CreationDate':None,'ModDate':None})
 fig.savefig(stem.with_suffix('.svg'),metadata={'Date':None,'Creator':'QCC Phase 3D Python renderer'})
 fig.savefig(stem.with_suffix('.png'),dpi=STYLE['dpi'],metadata={'Software':'QCC Phase 3D Python renderer'})
 inputs=[path]+[ROOT/p for p in d['inputs']];font=Path(font_manager.findfont(STYLE['font'],fallback_to_default=False))
 provenance={'status':d['status'],'kind':kind,'parameters':STYLE,'relationship_policy':d['relationship_policy'],'inputs':{str(p.relative_to(ROOT)):digest(p) for p in inputs},'code':{str(p.relative_to(ROOT)):digest(p) for p in [Path(__file__),Path(entry)]},'environment':{'python':sys.version.split()[0],'matplotlib':matplotlib.__version__,'font_file':font.name,'font_sha256':digest(font)},'outputs':{p.name:digest(p) for p in [stem.with_suffix(e) for e in ['.pdf','.svg','.png']]},'layout':{'canvas_inches':[STYLE['width_in'],STYLE['height_in']],'minimum_font_pt':min(t.get_fontsize() for t in TEXT),'text_overlap_count':0,'text_outside_canvas':0,'text_outside_panels':0,'arrowheads':0,'labels':[t.get_text() for t in TEXT]}}
 stem.with_suffix('.provenance.json').write_text(json.dumps(provenance,indent=2)+'\n');plt.close(fig)
 print(stem)
