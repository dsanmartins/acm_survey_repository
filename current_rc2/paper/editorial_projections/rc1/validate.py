"""Versioned editorial checks against preserved e3; no historical authority is changed."""
from pathlib import Path
from collections import Counter
import hashlib,json,re,subprocess,sys
P=Path(__file__).resolve().parent; B=P.parents[1]; A=B/'editorial_projections/e5'
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def ai(s):return re.search(rb'\\subsection\{AI-assisted.*?(?=\\subsection|\Z)',s,re.S).group()
def validate():
 ledger=json.loads((P/'editorial_changes.json').read_text())
 edits={(c['section'],c['line']):c for c in ledger}
 assert len(edits)==2
 m=json.loads((P/'manifest.json').read_text())
 assert (m['scientific_BD_version'],m['main_projection'],m['supplement_projection'])==('1.1.2','rc1','e2')
 for n,d in m['files'].items():assert h(P/n)==d,('RC1 source',n)
 for n,d in m['baseline_sources'].items():assert h(B/n)==d,('preserved baseline',n)
 assert h(B/'main_rc1.tex')==m['entry_sha256']
 counts={}
 for n in ['main.tex']+['sections/'+p.name for p in sorted((P/'sections').glob('*.tex'))]:
  old=(A/n).read_text();new=(P/n).read_text()
  # Sources and their ordering, cross-references, formulae and all scientific floats.
  patterns=[r'\\cite\w*(?:\[[^\]]*\])*\{[^}]+\}',r'\\ref\{[^}]+\}',r'\\label\{[^}]+\}',r'\$[^$]*\$',r'\\begin\{figure\}.*?\\end\{figure\}',r'\\begin\{table\}.*?\\end\{table\}']
  for pattern in patterns:assert re.findall(pattern,old,re.S)==re.findall(pattern,new,re.S),('structural/scientific drift',n,pattern)
  # Sentence punctuation is editorial. Compare numeric tokens without trailing punctuation.
  numbers=lambda s:Counter(re.findall(r'(?<![A-Za-z0-9])\d+(?:[.,/]\d+)*',s))
  assert numbers(old)==numbers(new),('numeric drift',n)
  if n=='main.tex':
   counts[n]={'citations':0,'recorded_preamble_and_draft_status_delta':True};continue
  oldlines=old.splitlines();newlines=new.splitlines();assert len(oldlines)==len(newlines)
  for i,(x,y) in enumerate(zip(oldlines,newlines)):
   if n.startswith('sections/') and x!=y:
    c=edits[(n.split('/')[-1],i+1)];assert (x,y)==(c['before'],c['after']),('unrecorded edit',n,i+1)
   assert re.findall(patterns[0],x)==re.findall(patterns[0],y),('citation moved between source-located prose blocks',n,i+1)
  counts[n]={'citations':len(re.findall(patterns[0],new)),'changed_lines':sum(x!=y for x,y in zip(oldlines,newlines))}
 expected=(A/'main.tex').read_text().replace('editorial_projections/e5/sections/','editorial_projections/rc1/sections/')
 expected=expected.replace('\\acmYear{2026}',r'''\acmYear{2026}
% RC1: publication identifiers are unassigned, not the class's sample values.
\acmDOI{}
\acmVolume{}
\acmNumber{}
\input{editorial_projections/rc1/pdf_metadata}
\input{editorial_projections/rc1/candidate_status}''')
 expected=expected.replace('\\maketitle\n','\\maketitle\n\\pagestyle{qccRC1standard}\n\\thispagestyle{qccRC1first}\n')
 assert (P/'main.tex').read_text()==expected,'Unrecorded metadata, layout, abstract or routing change'
 old=(A/'sections/03_methodology.tex').read_bytes();new=(P/'sections/03_methodology.tex').read_bytes()
 assert ai(old)==ai(new) and len(ai(new))==1759 and hashlib.sha256(ai(new)).hexdigest()=='90346e06389bf324f17eac2c7eac5c9caec96dfaa730ba0fb721c6131d2e7253'
 rq=rb'\\begin\{description\}.*?\\end\{description\}'
 assert re.search(rq,old,re.S).group()==re.search(rq,new,re.S).group()
 for n in ['08_threats.tex','10_data_code_availability.tex','06_cross_rq.tex']:
  assert (P/'sections'/n).read_bytes()==(A/'sections'/n).read_bytes(),('retained text',n)
 subprocess.run([sys.executable,'-B',str(B/'supplement/complementary_bd/v1_1_2/validate.py')],check=True)
 subprocess.run([sys.executable,'-B',str(B/'supplement/complementary_bd_editorial/v1_1_2_e2/render.py'),'--check'],check=True)
 return {'status':'PASS','scope':'RC1 bounded preservation against e5; submission readiness separately BLOCKED','AI_bytes':1759,'targeted_changed_blocks':len(edits),'section8_byte_identical':True,'new_scientific_memberships':0,'source_checks':counts}
if __name__=='__main__':print(json.dumps(validate(),indent=2))
