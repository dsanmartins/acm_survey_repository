"""Inspect local LaTeX/figure resources without rendering existing figures."""
from pathlib import Path
import re,ast,json,hashlib
ROOT=Path(__file__).resolve().parents[1];P=ROOT/'paper'
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()

def reachable(stem):
    found=set()
    def visit(p):
        p=p.resolve()
        if p in found:return
        assert p.is_file(),p;found.add(p)
        for name in re.findall(r'\\(?:input|include)\{([^}]+)\}',p.read_text()):
            q=P/name
            if not q.suffix:q=q.with_suffix('.tex')
            visit(q)
    visit(P/(stem+'.tex'));return found


def generator_for(name):
    if name=='study_selection_clean.pdf':return ['paper/figure_sources/study_selection_clean.py'],['paper/figures/study_selection.pdf','paper/figure_sources/fonts/DejaVuSans.ttf','paper/figure_sources/fonts/DejaVuSans-Bold.ttf']
    if name.startswith('taxonomy_') or name=='integrated_taxonomy.pdf':return ['paper/figures/fig02_taxonomy_tree.py','src/qcc/figure_utils.py','src/qcc/manuscript_figures.py'],['config/morphq_manifestations.json','taxonomies/categories.csv','data/scopes.csv','results/provenance.json']
    if name=='rq2_bubble.pdf':return ['paper/figures/fig03_rq2_bubble.py','src/qcc/evidence_view.py','src/qcc/acm_figure_support.py'],['config/morphq_manifestations.json','data/items.csv','data/scopes.csv','data/memberships.csv','taxonomies/categories.csv']
    if name=='rq2_test_levels.pdf':return ['paper/figures/rq2_test_levels.py','src/qcc/evidence_view.py','src/qcc/acm_figure_support.py'],['config/morphq_manifestations.json','data/items.csv','data/scopes.csv','data/memberships.csv']
    if name in ['rq1_concept_map.pdf','rq3_rq4_rq5_bridge.pdf']:return ['paper/figure_sources/conceptual_maps.py'],['paper/sections/05_results.tex','paper/sections/07_discussion.tex']
    if name=='assurance_reporting_schema.pdf':return ['paper/figure_sources/assurance_reporting_schema.py'],['paper/sections/06_cross_rq_synthesis.tex']
    if name=='circuit_illustration_main.pdf':return ['paper/figures/circuit_illustration_main.py','paper/figures/circuit_illustration.py'],[]
    if name=='circuit_illustration.pdf':return ['paper/figures/circuit_illustration.py'],[]
    if name=='rq_integration_a.pdf':return ['paper/figure_sources/rq_integration_a.py','paper/figure_sources/rq_integration_common.py'],['data/manuscript/phase3d_integration_design.json','results/consolidated/v1/coverage.csv','results/consolidated/v1/category_support.csv']
    raise AssertionError('Unregistered scientific figure resource '+name)


def check():
    docs={k:reachable(k) for k in ['main','supplement']};figures=[]
    for stem,paths in docs.items():
        for p in sorted(paths):
            for name in re.findall(r'\\includegraphics(?:\[[^\]]*\])?\{([^}]+)\}',p.read_text()):
                image=P/name
                assert image.is_file(),image
                code,inputs=generator_for(image.name)
                for rel in code:assert (ROOT/rel).is_file();ast.parse((ROOT/rel).read_text())
                for rel in inputs:assert (ROOT/rel).is_file(),rel
                side=image.with_suffix('.provenance.json')
                figures.append({'document':stem,'tex_source':str(p.relative_to(ROOT)),'graphic':str(image.relative_to(ROOT)),'sha256':h(image),'python_sources':{r:h(ROOT/r) for r in code},'explicit_local_inputs':{r:h(ROOT/r) for r in inputs},'historical_sidecar':str(side.relative_to(ROOT)) if side.is_file() else 'Source code retained; no pre-existing dedicated sidecar','historical_sidecar_preserved':image.name!='rq_integration_a.pdf'})
    return {'status':'PASS_LOCAL_RESOURCE_COMPLETENESS','latex_source_counts':{k:len(v) for k,v in docs.items()},'figure_uses':len(figures),'unique_graphics':len({r['graphic'] for r in figures}),'figures':figures,'scope':'Presence, source syntax and hashes; not a claim that every historical generator was executed or resealed.'}
if __name__=='__main__':
    result=check();out=ROOT/'reports/evidence/figure_resource_manifest.json';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps(result,indent=2)+'\n');print(json.dumps({k:v for k,v in result.items() if k!='figures'}))
