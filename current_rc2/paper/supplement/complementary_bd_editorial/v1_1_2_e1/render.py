"""Editorial projection e1 of unchanged scientific B+D v1.1.2; no classifications."""
from pathlib import Path
import argparse,csv,hashlib,importlib.util,json,re,subprocess,sys
P=Path(__file__).resolve().parent
D=P.parents[1]/'complementary_bd/v1_1_2'
def load_module():
 spec=importlib.util.spec_from_file_location('scientific_p04_renderer',D/'render_p04_table.py')
 mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def render():
 source=load_module()
 with (D/'p04_case_status.csv').open(newline='',encoding='utf-8') as f:rows=list(csv.DictReader(f))
 cases=[r for r in rows if r['illustrative_record']=='1']
 assert len(cases)==5 and sum(r['family_approved']=='true' for r in cases)==4
 cats={c['category_id']:c for c in json.loads((D/'canonical_adoption.json').read_text())['canonical_categories']}
 spec=''.join(r'>{\raggedright\arraybackslash}p{'+str(x)+r'\linewidth}' for x in source.WIDTHS)
 s=[r'\begin{longtable}{@{}'+spec+r'@{}}',r'\caption{Illustrative repository reports from the complementary fault taxonomy: four classified examples and one without a confirmed family assignment; historical counts unchanged.}\label{tab:bd-rq1-cases}\\',r'\toprule',r'Architectural category & Repository evidence and reported manifestation & Complementary phenomenon family & TOSEM localizer\\',r'\midrule\endfirsthead',r'\multicolumn{4}{l}{\emph{Table continued}}\\\toprule',r'Architectural category & Repository evidence and reported manifestation & Complementary phenomenon family & TOSEM localizer\\\midrule\endhead']
 for r in cases:
  kind,_,symptom=source.DISPLAY[r['case_id']]
  if r['family_approved']=='true':family=r'\textbf{Classified as:} '+cats[r['approved_category_id']]['category_name']+'.'
  else:
   assert r['family_state']=='PENDING' and not r['approved_category_id']
   family=r'\textbf{Unresolved: no confirmed family assignment.} Insufficient evidence for an underlying numerical stability mechanism.'
  locator=r['P04_locator'].replace('–','--').replace('pp. ',r'pp.~').replace('p. ',r'p.~').replace('Table ',r'Table~')
  issue=r['source_issue'].replace('#',r'\#').replace('_',r'\_')
  s.append(kind+' & '+r'\href{'+r['source_url']+'}{'+issue+'}: '+symptom+' & '+family+' & '+locator+r'\\')
 s += [r'\bottomrule',r'\end{longtable}']
 table='\n'.join(s)+'\n'
 section=(D/'section.tex').read_text()
 start=section.index('Each public issue has a distinct repository identifier.')
 stop=section.index('reproduced these defects.',start)+len('reproduced these defects.')
 section=section[:start]+'''Each public issue has a distinct repository identifier. Four reports have confirmed
phenomenon-family assignments in the complementary layer; the remaining report
has no confirmed assignment because the underlying mechanism is unresolved.
These are classifications of existing illustrative reports, not additional
publications or independent experiments. The research team has not independently
reproduced these defects.'''+section[stop:]
 section=section.replace(r'\input{supplement/complementary_bd/v1_1_2/p04_family_table}',r'\input{supplement/complementary_bd_editorial/v1_1_2_e1/p04_family_table}')
 section=section.replace('The two contextual P04 rows (CASE-02\nand CASE-03) remain outside the five illustrative cases. Four family memberships are approved only in the complementary layer;\nCASE-06 remains pending without an approved family.', 'The two contextual subcategories remain outside the five illustrative cases.\nFour family assignments are confirmed only in the complementary layer;\nthe TensorFlow Quantum issue 235 report remains without a confirmed family.')
 assert not re.search(r'CASE-\d\d|C002[679]|SA01-staging-definition-1|\\texttt\{v1\}',section+table)
 return {'section.tex':section,'p04_family_table.tex':table}
def check():
 subprocess.run([sys.executable,'-B',str(D/'validate.py')],check=True)
 manifest=json.loads((P/'manifest.json').read_text());sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
 assert manifest['scientific_version']=='1.1.2' and manifest['editorial_projection']=='e1'
 assert sha(D/'manifest.json')==manifest['scientific_manifest_sha256']
 for name,digest in manifest['files'].items():assert sha(P/name)==digest,('editorial hash',name)
 for name,text in render().items():assert (P/name).read_text()==text,('projection drift',name)
 return {'editorial_projection':'1.1.2/e1','scientific_change':False,'confirmed_families':4,'unresolved_family':1,'status':'PASS'}
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');parser.add_argument('--write',action='store_true');args=parser.parse_args()
 if args.check:print(json.dumps(check(),indent=2))
 elif args.write:
  for name,text in render().items():(P/name).write_text(text)
 else:sys.stdout.write(render()['section.tex'])
