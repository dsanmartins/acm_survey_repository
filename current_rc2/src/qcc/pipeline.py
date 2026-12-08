"""Deterministic, local-only analytical reproduction and draft figures."""
from pathlib import Path
import re, argparse, collections, csv, gzip, hashlib, io, json, os, shutil, subprocess, sys, tarfile
ROOT=Path(__file__).resolve().parents[2]
csv.field_size_limit(30000000)
def sha(b):return hashlib.sha256(b).hexdigest()
def rows(name):
 with (ROOT/name).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def jsonread(name):return json.loads((ROOT/name).read_text())
def csvbytes(rr):
 f=io.StringIO(newline='');w=csv.DictWriter(f,fieldnames=list(rr[0]),lineterminator='\n');w.writeheader();w.writerows(rr);return f.getvalue().encode()
def write(name,b):
 p=ROOT/name;p.parent.mkdir(parents=True,exist_ok=True);assert p.resolve().is_relative_to(ROOT);p.write_bytes(b)
def jsonbytes(v):return (json.dumps(v,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
def analyze():
 items=rows('data/items.csv');members=rows('data/memberships.csv');scopes=rows('data/scopes.csv');categories=rows('taxonomies/categories.csv')
 byitem={r['item_id']:r for r in items};byscope={r['scope_id']:r for r in scopes};bycat={(r['category_id'],r['category_version']):r for r in categories}
 assert len(items)==len(byitem)==1558 and len(scopes)==len(byscope)==5506
 assert len(members)==len({(r['scope_id'],r['category_id'],r['category_version']) for r in members})==3707
 pubs={r['paper_id'] for r in rows('data/publications.csv')};authorities={r['authority_id'] for r in rows('data/authorities.csv')}
 for i in items:assert i['paper_id'] in pubs and i['item_id'].startswith(i['paper_id']+'-'+i['rq']+'-') and i['evidence_locator']
 sm=collections.defaultdict(dict)
 for m in members:
  s=byscope[m['scope_id']];c=bycat[(m['category_id'],m['category_version'])]
  assert s['scientific_state']=='APPROVED_POSITIVE' and m['item_id'] in byitem
  assert m['paper_id']==s['paper_id']==byitem[m['item_id']]['paper_id']
  assert m['axis']==s['axis']==c['axis'] and m['rq']==s['rq']==c['rq']
  sm[m['scope_id']][m['category_id']]=m['category_version']
 for s in scopes:
  assert s['scope_id']==s['item_id']+'::'+s['axis'] and s['item_id'] in byitem
  assert s['authority_id'] in authorities or s['authority_id']=='UNRESOLVED'
  if s['scientific_state'].startswith('APPROVED'):
   assert s['authority_id'] in authorities and json.loads(s['approved_set_json'])==sm[s['scope_id']]
   assert bool(sm[s['scope_id']])==(s['scientific_state']=='APPROVED_POSITIVE')
  else:assert s['approved_set_json']=='' and not sm[s['scope_id']]
 coverage=[]
 for rq in ['RQ1','RQ2','RQ3','RQ4','RQ5']:
  ss=[s for s in scopes if s['rq']==rq];ii=[i for i in items if i['rq']==rq];states=collections.Counter(s['scientific_state'] for s in ss)
  coverage.append(dict(rq=rq,source_publications=len({i['paper_id'] for i in ii}),source_items=len(ii),original_scopes=len(ss),approved_or_resolved_sets=states['APPROVED_POSITIVE']+states['APPROVED_SCOPED_NONPOSITIVE'],positive_sets=states['APPROVED_POSITIVE'],scoped_nonpositive_sets=states['APPROVED_SCOPED_NONPOSITIVE'],positive_memberships=sum(m['rq']==rq for m in members),unapproved_or_incomplete=states['INCOMPLETE']+states['CONTEXT_PROPOSAL_UNAPPLIED'],context_application_proposals=states['CONTEXT_PROPOSAL_UNAPPLIED']))
 for r in coverage:assert {k:v for k,v in r.items() if k!='rq'}==jsonread('data/provenance/reference_totals.json')[r['rq']]
 counts=[]
 for (cid,version),c in sorted(bycat.items()):
  mm=[m for m in members if m['category_id']==cid and m['category_version']==version]
  counts.append(dict(rq=c['rq'],axis=c['axis'],category_id=cid,category_version=version,category_name=c['category_name'],memberships=len(mm),unique_items=len({m['item_id'] for m in mm}),unique_publications=len({m['paper_id'] for m in mm})))
 ref={(r['category_id'],r['category_version']):r for r in rows('data/provenance/reference_categories.csv')}
 for r in counts:
  for k in ['memberships','unique_items','unique_publications']:assert r[k]==int(ref[(r['category_id'],r['category_version'])][k])
 joint=collections.defaultdict(dict)
 for m in members:
  if m['rq']=='RQ2':joint[m['item_id']][m['axis']]=m['category_id']
 cells=collections.defaultdict(list)
 for iid,j in joint.items():
  if 'technique_family' in j and 'analysis_mode' in j:cells[(j['technique_family'],j['analysis_mode'])].append(iid)
 names={c['category_id']:c['category_name'] for c in categories};bubble=[]
 for (family,mode),ids in sorted(cells.items()):
  pp=sorted({byitem[i]['paper_id'] for i in ids})
  bubble.append(dict(analysis_mode=mode,analysis_mode_label=names[mode],technique_family=family,technique_family_label=names[family],distinct_publications=len(pp),source_items=len(ids),item_ids_json=json.dumps(sorted(ids)),paper_ids_json=json.dumps(pp)))
 assert len(bubble)==28 and sum(r['source_items'] for r in bubble)==383 and len(joint)==451
 expected={(r['x_technique_family'],r['y_analysis_mode']):r for r in rows('data/provenance/reference_rq2_bubble.csv')}
 for r in bubble:
  e=expected[(r['technique_family'],r['analysis_mode'])]
  assert r['distinct_publications']==int(e['bubble_unique_publications']) and r['source_items']==int(e['supporting_items'])
  assert json.loads(r['item_ids_json'])==json.loads(e['item_ids_json']) and json.loads(r['paper_ids_json'])==json.loads(e['paper_ids_json'])
 refs=rows('data/rq5_item_references.csv');assert len(refs)==115
 for r in refs:assert byitem[r['rq5_item_id']]['paper_id']==r['paper_id']==byitem[r['referenced_item_id']]['paper_id']
 for r in rows('data/claim_links.csv'):
  assert set(json.loads(r['supporting_item_ids_json']))<=byitem.keys() and set(json.loads(r['supporting_publication_ids_json']))<=pubs
 assert not any(m['axis']=='model_observability' for m in members)
 assert sum(s['scientific_state']=='CONTEXT_PROPOSAL_UNAPPLIED' for s in scopes)==89
 assert {m['item_id'] for m in members if m['category_id']=='SYN-RQ5-C0008'}=={'LC0034-RQ5-001','LC0034-RQ5-002','LC0040-RQ5-001','LC0040-RQ5-002'}
 return coverage,counts,bubble

def validate():
 from .methodology import validate as validate_methodology
 validate_methodology(ROOT)
 from .effective_screening import validate as validate_effective_screening
 validate_effective_screening(ROOT)
 from .bibliography import validate as validate_bibliography
 validate_bibliography(ROOT)
 for name,h in jsonread('data/provenance/input_hashes.json').items():assert sha((ROOT/name).read_bytes())==h,('INPUT_CHANGED',name)
 coverage,counts,bubble=analyze()
 for name,rr in [('coverage.csv',coverage),('category_support.csv',counts),('rq2_bubble.csv',bubble)]:
  p=ROOT/'results'/name
  if p.exists():assert p.read_bytes()==csvbytes(rr),('GENERATED_RESULT_DRIFT',name)
 stats=ROOT/'results/figure_statistics.json'
 if stats.exists():
  v=json.loads(stats.read_text());assert v['joint_source_items']==383 and v['observed_cells']==28 and v['excluded_items']==68
 from .results_tables import validate as validate_results_tables
 validate_results_tables()
 from .presentation import validate as validate_presentation
 validate_presentation()
 from .cross_rq import validate as validate_cross_rq
 validate_cross_rq(ROOT)
 return dict(validation='PASS',items=1558,scopes=5506,memberships=3707,represented_categories=86,rq2_joint_items=383,rq2_cells=28,official_mutations=0)

def reproduce():
 # Regenerate derived outputs only. Never overwrite curated scientific inputs.
 from .presentation import reproduce as reproduce_presentation
 reproduce_presentation()
 from .bibliography import reproduce as reproduce_bibliography
 reproduce_bibliography(ROOT)
 coverage,counts,bubble=analyze()
 for n,rr in [('coverage.csv',coverage),('category_support.csv',counts),('rq2_bubble.csv',bubble)]:write('results/'+n,csvbytes(rr))
 write('results/provenance.json',jsonbytes(dict(input_manifest_sha256=sha((ROOT/'data/provenance/input_hashes.json').read_bytes()),aggregation='Exact scientific scope/membership keys; unique publication union within each category/joint cell.',random_sampling=False,official_RQ3_RQ5_FULL_created=0,pending_pairing_links=58)))
 from .results_tables import reproduce as reproduce_results_tables
 reproduce_results_tables()
 print(json.dumps(dict(reproduced=['coverage','category_support','rq2_bubble','results_tables'],validation=validate())))

def figures():
 validate()
 from .presentation_figures import figures as render_figures
 render_figures()


def paper():
 paperdir=ROOT/'paper';build=paperdir/'build';build.mkdir(exist_ok=True)
 for name in ['main.tex','references.bib']:assert (paperdir/name).is_file()
 active=re.findall(r'\\input\{(sections/[^}]+)\}',(paperdir/'main.tex').read_text())
 assert len(active)==len(set(active))==9 and all((paperdir/(name+'.tex')).is_file() for name in active)
 if not shutil.which('pdflatex'):raise RuntimeError('pdflatex required; install TeX Live with acmart separately')
 if not subprocess.check_output(['kpsewhich','acmart.cls'],text=True).strip():raise RuntimeError('ACM acmart class missing')
 env=dict(os.environ,TEXMFVAR=str(ROOT/'.cache/texlive'),TEXMFCONFIG=str(ROOT/'.cache/texlive-config'),TMPDIR=str(ROOT/'.cache/tmp'),SOURCE_DATE_EPOCH='0',FORCE_SOURCE_DATE='1')
 from .bibliography import render
 assert (paperdir/'references.bib').read_text()==render(), 'BIBLIOGRAPHY_DRIFT: render admitted metadata offline'
 logs=[]
 commands=[['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory=build','main.tex'],
           ['bibtex','main'],
           ['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory=build','main.tex'],
           ['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory=build','main.tex']]
 for command in commands:
  runenv=dict(env)
  if command[0]=='bibtex':runenv.update(BIBINPUTS=str(paperdir)+os.pathsep)
  result=subprocess.run(command,cwd=build if command[0]=='bibtex' else paperdir,env=runenv,capture_output=True,text=True)
  logs.append(result.stdout+result.stderr)
  if result.returncode:
   (build/'compile.log').write_text('\n'.join(logs));raise RuntimeError('Manuscript/bibliography compilation failed; see paper/build/compile.log')
 (build/'compile.log').write_text('\n'.join(logs))
 final=(build/'main.log').read_text()
 assert 'There were undefined references' not in final and 'Citation `' not in final
 assert 'Float too large' not in final, 'MANUSCRIPT_FLOAT_OVERFLOW'
 assert (build/'main.bbl').stat().st_size>0 and (build/'main.pdf').stat().st_size>0
 for stem in ['study_selection','integrated_taxonomy','rq2_bubble']:
  assert 'figures/'+stem+'.pdf' in final, ('FIGURE_NOT_INCLUDED',stem)
 supplement_logs=[]
 for command in [
  ['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory=build','supplement.tex'],
  ['bibtex','supplement'],
  ['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory=build','supplement.tex'],
  ['pdflatex','-no-shell-escape','-interaction=nonstopmode','-halt-on-error','-output-directory=build','supplement.tex']]:
  runenv=dict(env)
  if command[0]=='bibtex':runenv.update(BIBINPUTS=str(paperdir)+os.pathsep)
  run=subprocess.run(command,cwd=build if command[0]=='bibtex' else paperdir,env=runenv,capture_output=True,text=True)
  supplement_logs.append(run.stdout+run.stderr)
  if run.returncode:
   (build/'supplement_compile.log').write_text('\n'.join(supplement_logs));raise RuntimeError('Supplement compilation failed')
 (build/'supplement_compile.log').write_text('\n'.join(supplement_logs))
 supplement=(build/'supplement.log').read_text()
 assert 'Float too large' not in supplement and 'There were undefined references' not in supplement
 assert 'undefined citations' not in supplement and 'Citation `' not in supplement
 assert 'supplements/control_inventory.tex' in supplement
 assert 'supplements/research_agenda.tex' in supplement, 'AGENDA_TABLE_NOT_INCLUDED'
 for path in (paperdir/'tables').glob('*.tex'):assert 'tables/'+path.name in final+supplement, ('TABLE_NOT_INCLUDED',path.name)
 for path in (paperdir/'presentation_tables').glob('*.tex'):assert 'presentation_tables/'+path.name in final, ('COMPARISON_NOT_INCLUDED',path.name)
 print('PASS: manuscript and supplement compiled; main comparisons and all numerical inventories included; no undefined citations')


def public_export():
 paths=jsonread('config/public_files.json');assert len(paths)==len(set(paths))
 dest=ROOT/'dist/public-artifact';dest.mkdir(parents=True,exist_ok=True)
 for name in paths:
  p=ROOT/name;assert p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(ROOT)
  assert not name.startswith(('RQ1/','RQ2/','RQ3/','RQ4/','RQ5/','scientific_synthesis_all_rqs_v1/','docs/internal/','.git/','.venv/','.cache/'))
  if p.suffix in ['.csv','.json','.md','.py','.tex','.bib','.txt']:
   text=p.read_text();assert chr(47)+'home'+chr(47) not in text,('HOST_PATH',name)
   assert '-----BEGIN '+'PRIVATE KEY-----' not in text and '-----BEGIN '+'RSA PRIVATE KEY-----' not in text
  out=dest/name;out.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(p,out)
 manifest={name:sha((dest/name).read_bytes()) for name in paths};(dest/'PUBLIC_FILE_HASHES.json').write_bytes(jsonbytes(manifest))
 archive=ROOT/'dist/qcc-public-artifact.tar.gz'
 with archive.open('wb') as stream:
  with gzip.GzipFile(filename='',fileobj=stream,mode='wb',mtime=0) as compressed:
   with tarfile.open(fileobj=compressed,mode='w') as tar:
    for name in sorted(paths+['PUBLIC_FILE_HASHES.json']):
     raw=(dest/name).read_bytes();info=tarfile.TarInfo('qcc-public-artifact/'+name);info.size=len(raw);info.mode=0o644;info.mtime=0;tar.addfile(info,io.BytesIO(raw))
 with tarfile.open(archive) as tar:assert set(tar.getnames())=={'qcc-public-artifact/'+name for name in paths+['PUBLIC_FILE_HASHES.json']}
 print(json.dumps(dict(draft_public_export=str(dest.relative_to(ROOT)),draft_archive=str(archive.relative_to(ROOT)),allowlisted_files=len(paths),private_archives_exported=0,license_approval='PENDING_NO_PUBLIC_RELEASE_AUTHORIZED')))

def main():
 parser=argparse.ArgumentParser();parser.add_argument('command',choices=['validate','reproduce','figures','paper','public-export']);a=parser.parse_args()
 if a.command=='validate':print(json.dumps(validate()))
 else:{'reproduce':reproduce,'figures':figures,'paper':paper,'public-export':public_export}[a.command]()
if __name__=='__main__':main()
