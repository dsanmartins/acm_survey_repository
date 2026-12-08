"""Public editorial projection e2; scientific B+D v1.1.2 and e1 stay immutable."""
from pathlib import Path
import argparse,hashlib,importlib.util,json,re,subprocess,sys
P=Path(__file__).resolve().parent
E1=P.with_name('v1_1_2_e1');D=P.parents[1]/'complementary_bd/v1_1_2'
def parent_projection():
 spec=importlib.util.spec_from_file_location('editorial_e1',E1/'render.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod
def render():
 rendered=parent_projection().render();section=rendered['section.tex']
 rules=json.loads((P/'projection_rules.json').read_text())
 for key,name in rules['publication_names'].items():
  section=section.replace(key+r'~\citep{BD'+key+'}',name+r'~\citep{BD'+key+'}')
 section=section.replace(r'Q-PAC~\citep{BDP06}, Q-PAC;',r'Q-PAC~\citep{BDP06};')
 section=section.replace('v1_1_2_e1/p04_family_table','v1_1_2_e2/p04_family_table')
 old='Nine rows are ratified with the reservations shown; C02 (P03/RQ3) is contextual only and contributes no positive.'
 new=r"The table contains nine classified observations with the interpretation limits shown. SonarQiskit's input programs provide contextual evidence only, not a positive representation assignment (author version, pp.~7--8, Section~2.2)."
 assert old in section;section=section.replace(old,new)
 for code,locator in rules['coding_locators'].items():
  pattern=re.compile(r'(?m)^'+code+r': ([^&]+?) &')
  section,count=pattern.subn(lambda m:m[1]+r'\newline '+locator+' &',section)
  assert count==1,(code,count)
 start=section.index(r'\paragraph{Version and dependency register.}')
 section=section[:start]+rules['source_versions_and_dependencies']+'\n\n'+rules['technical_note']+'\n'
 assert section.count(r'\begin{longtable}')==2 # source and observation tables; P04 separately included
 assert not re.search(r'\b(?:P\d{2}|C\d{2}|CASE-\d{2}|LC\d{4}|Phase 8F)\b|SYN-RQ|Disposition and audit trail|communicated coauthor',re.sub(r'\\citep?\{[^}]+\}','',section))
 assert not re.search(r'\\input\{[^}]*evidence_register',section)
 assert rendered['p04_family_table.tex']==(E1/'p04_family_table.tex').read_text()
 return {'section.tex':section,'p04_family_table.tex':rendered['p04_family_table.tex']}
def check():
 subprocess.run([sys.executable,'-B',str(E1/'render.py'),'--check'],check=True)
 sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest();m=json.loads((P/'manifest.json').read_text())
 assert m['scientific_version']=='1.1.2' and m['editorial_projection']=='e2'
 assert sha(D/'manifest.json')==m['scientific_manifest_sha256'] and sha(E1/'manifest.json')==m['e1_manifest_sha256']
 assert (P/'technical_register_S23.tex').read_bytes()==(D/'evidence_register.tex').read_bytes()
 assert sha(P/'technical_register_S23.tex')==m['preserved_S23_sha256']
 for n,h in m['files'].items():assert sha(P/n)==h,('editorial file hash',n)
 for n,t in render().items():assert (P/n).read_text()==t,('editorial drift',n)
 return {'status':'PASS','scientific_version':'1.1.2','editorial_projection':'e2','scientific_change':False,'technical_S23_byte_identical':True,'confirmed_families':4,'unresolved_family':1}
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--check',action='store_true');parser.add_argument('--write',action='store_true');args=parser.parse_args()
 if args.check:print(json.dumps(check(),indent=2))
 elif args.write:
  for n,t in render().items():(P/n).write_text(t)
 else:sys.stdout.write(render()['section.tex'])
