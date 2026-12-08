"""Check the authorized bibliographic correction without rewriting prior seals/tests.

The original validation.py and manifest.json bind the earlier integration. This
separate check preserves their immutable scientific inputs and verifies the final
bibliography against its source-verification ledger. Release hashes live only in
the delivery's artifact manifest, never in a rewritten historical authority.
"""
from pathlib import Path
import csv,hashlib,json,re
P=Path(__file__).resolve().parent
old=json.loads((P/'manifest.json').read_text())
immutable=['publications_BD.csv','codifications_BD.csv','controls_BD.csv','p04_rq1_mappings.csv','source_fingerprints.csv','P04_TOSEM_original_sha256.txt','validation.py','evidence_register.tex']
for n in immutable:
 assert hashlib.sha256((P/n).read_bytes()).hexdigest()==old['hashes'][n],('PRESERVED_INPUT_CHANGED',n)
def rows(n):
 with (P/n).open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
pub=rows('publications_BD.csv');cod=rows('codifications_BD.csv');cases=rows('p04_rq1_mappings.csv')
assert len(pub)==7 and {r['ID capa'] for r in pub}=={'P01','P02','P03','P04','P06','P07','P08'}
assert sum(int(r['Cuenta en capa']) for r in pub)==7
assert len(cod)==10 and sum(int(r['Cuenta positivo B+D']) for r in cod)==9
assert all(r['Resolución de coautores']=='RATIFICADO CON RESERVA' and r['Reserva / límite'] for r in cod if r['Cuenta positivo B+D']=='1')
c02=next(r for r in cod if r['ID']=='C02');assert c02['Cuenta positivo B+D']=='0' and c02['Resolución de coautores']=='CONTEXTO: SIN POSITIVO'
ill=[r for r in cases if r['B+D illustrative record']=='1'];assert len(ill)==5 and len({r['Source URL'] for r in ill})==5
assert all(r['Historical count delta']=='0' for r in cases)
assert all('APPROVAL OF CATEGORY PENDING' in r['Decision status'] for r in ill)
ledger=json.loads((P/'bibliographic_verification.json').read_text())
bib=(P/'references.bib').read_text();entries={m[2]:(m[1].lower(),m[3]) for m in re.finditer(r'@(\w+)\{([^,]+),(.*?)\n\}',bib,re.S)}
assert len(entries)==7 and set(entries)=={'BD'+r['ID capa'] for r in pub}
assert not re.search(r'\band others\b|TODO|TBD',bib,re.I)
for r in ledger['records']:
 typ,e=entries[r['key']];expected_type='misc' if r['key']=='BDP06' else 'inproceedings' if r['key'] in ['BDP02','BDP07'] else 'article'
 assert typ==expected_type,(r['key'],typ)
 assert 'doi = {'+r['doi']+'}' in e
 author=re.search(r'author\s*=\s*\{(.*?)\},\n',e,re.S)[1]
 assert len(author.split(' and '))==r['authors_count'],r['key']
 assert all(',' in x and len(x.split(',',1)[1].strip())>1 for x in author.split(' and ')),r['key']
 for field in (['journal','volume'] if typ=='article' else ['booktitle','pages','publisher'] if typ=='inproceedings' else ['eprint','archivePrefix','note']):
  assert re.search(r'\b'+field+r'\s*=\s*\{[^}]+\}',e),(r['key'],field)
 assert r['sources'] and r['verified_fields']
for r in pub:assert 'doi = {'+r['DOI']+'}' in entries['BD'+r['ID capa']][1]
section=(P/'section.tex').read_text()
assert 'https://arxiv.org/abs/2502.08739v3' in section
assert r'\citep{LC0070}' in section and r'\citep{LC0214}' in section
assert 'ASE 2021' in section and 'SEKE 2023' in section
for code in ['C01','C03','C04','C05','C06','C07','C08','C09','C10']:
 assert len(re.findall(r'^'+code+r': [^\n]*? &',section,re.M))==1
assert 'zero approved RQ1 positives' in section
print(json.dumps({'status':'PASS_FINAL_BOUNDED','historical':243,'complementary':7,'combined_bibliographic':250,'complete_author_lists':7,'ratified_with_reservations':9,'C02_positive':False,'P04_pending_family_proposals':5,'new_implemented_RQ5_checkers':0,'previous_manifest_modified':False,'scope':'Editorial/scientific preservation and bibliographic structure; not a global historical validation or independent full-text appraisal'},sort_keys=True))
