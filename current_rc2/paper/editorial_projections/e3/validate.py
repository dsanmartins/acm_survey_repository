"""Bounded language-projection checks; scientific authorities are never resealed."""
from pathlib import Path
import hashlib,json,re,subprocess,sys
P=Path(__file__).resolve().parent;B=P.parents[1];W=B.parent
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def ai(raw):return re.search(rb'\\subsection\{AI-assisted.*?(?=\\subsection|\Z)',raw,re.S).group()
def normalize(s):return s.replace('editorial_projections/e3/sections/','sections/')
def validate():
 m=json.loads((P/'manifest.json').read_text());assert m['scientific_BD_version']=='1.1.2' and m['main_projection']=='e3' and m['supplement_projection']=='e2'
 for n,d in m['files'].items():assert h(P/n)==d,('e3 hash',n)
 for n,d in m['baseline_sources'].items():assert h(B/n)==d,('preserved baseline',n)
 assert h(B/'main_e3.tex')==m['entry_sha256']
 for n in ['main.tex']+['sections/'+p.name for p in sorted((P/'sections').glob('*.tex'))]:
  old=(B/n).read_text();new=normalize((P/n).read_text())
  for pattern in [r'\\(?:cite\w*|ref|label)(?:\[[^\]]*\])*\{[^}]+\}',r'\$[^$]*\$',r'\\begin\{figure\}.*?\\end\{figure\}',r'\\begin\{table\}.*?\\end\{table\}',r'(?<![A-Za-z])\d[\d.,/]*']:
   assert re.findall(pattern,old,re.S)==re.findall(pattern,new,re.S),('structural/scientific drift',n,pattern)
 old=(B/'sections/03_methodology.tex').read_bytes();new=(P/'sections/03_methodology.tex').read_bytes()
 assert ai(old)==ai(new) and len(ai(new))==1759 and hashlib.sha256(ai(new)).hexdigest()=='90346e06389bf324f17eac2c7eac5c9caec96dfaa730ba0fb721c6131d2e7253'
 assert re.search(r'\\begin\{description\}.*?\\end\{description\}',old.decode(),re.S).group()==re.search(r'\\begin\{description\}.*?\\end\{description\}',new.decode(),re.S).group()
 old=(B/'sections/08_threats.tex').read_text();new=(P/'sections/08_threats.tex').read_text();added=' The seven-field reporting schema is an interpretive synthesis of source comparisons, and its consistency and practical utility across independent users have not been empirically evaluated.'
 assert new.count(added)==1 and new.replace(added,'')==old, 'All original threats and reservations must remain byte-identical'
 assert (P/'sections/10_data_code_availability.tex').read_bytes()==(B/'sections/10_data_code_availability.tex').read_bytes()
 subprocess.run([sys.executable,'-B',str(B/'supplement/complementary_bd_editorial/v1_1_2_e2/render.py'),'--check'],check=True)
 return {'status':'PASS','scope':'Main language e3; scientific v1.1.2 and supplement e2 unchanged','AI_bytes':1759,'new_scientific_memberships':0,'all_original_section8_text_preserved':True}
if __name__=='__main__':print(json.dumps(validate(),indent=2))
