#!/usr/bin/env python3
"""Explicit consolidated-v1 route; no historical target/validator is redirected."""
from pathlib import Path
import argparse,csv,hashlib,io,json,os,re,shutil,subprocess,sys,time
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'src'))
from qcc.evidence_view import build_view,load_relation,jsonbytes
from qcc.evidence_tables import render
RECORD=ROOT/'docs/m7_integration_2026-11-18'
VIEW=ROOT/'results/consolidated/v1'
FIGURES=ROOT/'paper/figures/consolidated'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def ai_section(text):return re.search(r'\\subsection\{AI-assisted research activities and researcher oversight\}.*?(?=\\subsection\{)',text,re.S)[0]
def guard():
    b=json.loads((ROOT/'docs/editorial_integrity/v5/baseline.json').read_text())
    for group in ['scientific','predecessor_controls','original_scientific_pdfs','original_figure_provenance']:
        for path,info in b[group].items():assert sha(ROOT/path)==info['sha256'],('HISTORICAL_INPUT_OR_CONTROL_CHANGED',path)
    g=json.loads((ROOT/'docs/phase3_3_preparation/section_3_5_guard.json').read_text())
    raw=(ROOT/g['path']).read_bytes();text=raw.decode();section=re.search(rb'\\subsection\{AI-assisted research activities and researcher oversight\}.*?(?=\\subsection\{)',raw,re.S)[0]
    assert len(section)==1759 and hashlib.sha256(section).hexdigest()==g['sha256'],'SECTION_3_5_CHANGED'
    assert re.findall(r'\\subsection\{([^}]+)\}',text)==g['subsections'],'SECTION_3_5_RELOCATED'
    from qcc.pipeline import analyze,csvbytes
    for name,data in zip(['coverage','category_support','rq2_bubble'],analyze()):
        assert (ROOT/f'results/{name}.csv').read_bytes()==csvbytes(data),('V5_NUMERICAL_REFERENCE_CHANGED',name)
    return build_view(ROOT,load_relation(ROOT))
def generate():
    data=guard();VIEW.mkdir(parents=True,exist_ok=True)
    for name,raw in data.items():(VIEW/name).write_bytes(raw)
    (VIEW/'manifest.json').write_bytes(jsonbytes({k:hashlib.sha256(v).hexdigest() for k,v in data.items()}))
    for name,text in render(data).items():(ROOT/name).write_text(text)
    print(data['summary.json'].decode())
def run_stage(label,command):
    RECORD.mkdir(exist_ok=True)
    stamp=time.time_ns();result=subprocess.run(command,cwd=ROOT,env=dict(os.environ,PYTHONPATH=str(ROOT/'src'),PYTHONDONTWRITEBYTECODE='1',QCC_PYTHON=sys.executable,MPLCONFIGDIR=str(ROOT/'.cache/consolidated_v1/mpl')),capture_output=True,text=True)
    log=RECORD/f'{label}_{stamp}.log';log.write_text(result.stdout+result.stderr)
    with (RECORD/'execution_records.jsonl').open('a') as f:f.write(json.dumps(dict(stage=label,command=command,returncode=result.returncode,log=str(log.relative_to(ROOT))))+'\n')
    assert result.returncode==0,('STAGE_FAILED',label,result.returncode,str(log))
def figures():
    guard();work=ROOT/'.cache/consolidated_v1'/('render_'+str(time.time_ns()));work.mkdir(parents=True)
    for label,script in [('taxonomy','fig02_taxonomy_tree.py'),('figure4','fig03_rq2_bubble.py'),('levels','rq2_test_levels.py')]:
        run_stage(label,[sys.executable,'-B',str(ROOT/'paper/figures'/script),'--output-dir',str(work)])
    index=json.loads((work/'taxonomy_views.json').read_text())['views']
    scientific_ids=[cid for r in index if r['stem'].startswith('taxonomy_rq') for cid in r['category_ids']]
    assert len(scientific_ids)==86 and len(set(scientific_ids))==86,'TAXONOMY_COVERAGE_CHANGED'
    FIGURES.mkdir(exist_ok=True)
    for p in work.iterdir():
        if p.suffix in ['.pdf','.png','.svg','.json']:shutil.copyfile(p,FIGURES/p.name)
    snippets=[]
    for entry in index:
        if entry['stem'].startswith('taxonomy_rq'):
            snippets.extend([r'\begin{center}',r'\includegraphics[width=\linewidth,height=.90\textheight,keepaspectratio]{figures/consolidated/'+entry['stem']+'.pdf}',r'\end{center}',r'\clearpage'])
    (ROOT/'paper/supplements/taxonomy_views.tex').write_text('\n'.join(snippets)+'\n')
    (VIEW/'figure_generation.json').write_bytes(jsonbytes(dict(version='consolidated-v1',work=str(work.relative_to(ROOT)),taxonomy_ids=scientific_ids,
      files={str(p.relative_to(ROOT)):sha(p) for p in sorted(FIGURES.iterdir()) if p.is_file()})))
    print('PASS: affected figures regenerated; 86 categories; original scientific PDFs preserved')
def check():
    data=guard()
    for name,raw in data.items():assert (VIEW/name).read_bytes()==raw,('DERIVED_DRIFT',name)
    for name,text in render(data).items():assert (ROOT/name).read_text()==text,('GENERATED_TABLE_DRIFT',name)
    print(json.dumps(dict(status='PASS_CONSOLIDATED_V1',summary=json.loads(data['summary.json']),historical_gates='UNCHANGED',section_3_5='1759_BYTES_IDENTICAL'),indent=2))
def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('action',choices=['generate','figures','paper','check']);args=ap.parse_args()
    if args.action=='generate':generate()
    elif args.action=='figures':figures()
    elif args.action=='paper':check();run_stage('compile',['bash',str(ROOT/'paper/build_consolidated.sh')])
    else:check()
if __name__=='__main__':main()
