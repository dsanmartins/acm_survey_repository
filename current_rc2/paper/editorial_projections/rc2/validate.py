"""Bounded RC2 preservation; no historic authority replacement or approval."""
from pathlib import Path
import hashlib,json,re,subprocess,sys
P=Path(__file__).resolve().parent;B=P.parents[1];A=B/'editorial_projections/rc1'
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def validate():
 m=json.loads((P/'manifest.json').read_text())
 for n,d in m['files'].items():assert h(P/n)==d,('RC2 source',n)
 for n,d in m['baseline_sources'].items():assert h(B/n)==d,('Baseline changed',n)
 assert h(B/'main_rc2.tex')==m['entry_sha256']
 for p in (P/'sections').glob('*.tex'):assert p.read_bytes()==(A/'sections'/p.name).read_bytes(),p.name
 old=(A/'main.tex').read_text();new=(P/'main.tex').read_text();change=json.loads((P/'format_changes.json').read_text());expected=old
 for c in change:assert expected.count(c['before'])==1,c['id'];expected=expected.replace(c['before'],c['after'])
 assert new==expected,'Unrecorded preamble/author/routing/content change'
 assert not any(x in new for x in ['patchcmd','fancypagestyle','qccRC1standard','hyxmp@','nonacm'])
 ai=re.search(rb'\\subsection\{AI-assisted.*?(?=\\subsection|\Z)',(P/'sections/03_methodology.tex').read_bytes(),re.S).group()
 assert len(ai)==1759 and hashlib.sha256(ai).hexdigest()=='90346e06389bf324f17eac2c7eac5c9caec96dfaa730ba0fb721c6131d2e7253'
 pattern=r'\\cite\w*(?:\[[^\]]*\])*\{[^}]+\}'
 cites=[x for p in sorted((P/'sections').glob('*.tex')) for x in re.findall(pattern,p.read_text())];assert len(cites)==170,len(cites)
 subprocess.run([sys.executable,'-B',str(A/'validate.py')],check=True,stdout=subprocess.DEVNULL)
 return {'bounded_preservation':'PASS','section_files_byte_identical_to_RC1':True,'citation_groups':len(cites),'AI_bytes':len(ai),'AI_sha256':hashlib.sha256(ai).hexdigest(),'new_scientific_classifications':0,'submission_readiness':'BLOCKED_UNASSIGNED_REFERENCE_DISPOSITION','historical_global_validation':'BLOCKED'}
if __name__=='__main__':print(json.dumps(validate(),indent=2))
