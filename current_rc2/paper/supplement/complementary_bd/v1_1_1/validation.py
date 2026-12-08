"""Read-only verification of the separate B+D layer; no historical resealing."""
from pathlib import Path
import csv,hashlib,json,re
P=Path(__file__).resolve().parent
m=json.loads((P/'manifest.json').read_text())
for name,digest in m['hashes'].items():
 assert hashlib.sha256((P/name).read_bytes()).hexdigest()==digest, ('BD_CONTENT_CHANGED',name)
def rows(name):return list(csv.DictReader((P/name).open(encoding='utf-8-sig',newline='')))
pub=rows('publications_BD.csv');cod=rows('codifications_BD.csv');cases=rows('p04_rq1_mappings.csv')
expected={'P01':'10.1007/s10664-026-10825-3','P02':'10.5220/0013533800004525','P03':'10.1016/j.softx.2026.102767','P04':'10.1145/3788677','P06':'10.48550/arXiv.2311.17705','P07':'10.5220/0013561000004525','P08':'10.3897/jucs.99348'}
assert len(pub)==7 and {r['ID capa']:r['DOI'] for r in pub}==expected
assert all(r['Cuenta en capa']=='1' for r in pub)
assert len(cod)==10 and {r['ID'] for r in cod}=={f'C{i:02}' for i in range(1,11)}
positive=[r for r in cod if r['Cuenta positivo B+D']=='1']
assert len(positive)==9 and all(r['Resolución de coautores']=='RATIFICADO CON RESERVA' and r['Reserva / límite'] for r in positive)
c02=next(r for r in cod if r['ID']=='C02');assert c02['Cuenta positivo B+D']=='0' and c02['Resolución de coautores']=='CONTEXTO: SIN POSITIVO'
illustrative=[r for r in cases if r['B+D illustrative record']=='1']
assert len(cases)==7 and len(illustrative)==len({r['Source URL'] for r in illustrative})==5
assert all(r['Historical count delta']=='0' for r in cases)
assert all('APPROVAL OF CATEGORY PENDING' in r['Decision status'] for r in illustrative)
assert {r['ID'] for r in illustrative}=={'CASE-01','CASE-04','CASE-05','CASE-06','CASE-07'}
section=(P/'section.tex').read_text()
for code in ['C01','C03','C04','C05','C06','C07','C08','C09','C10']:
 assert len(re.findall(r'^'+code+r': [^\n]*? &',section,re.M))==1, ('CODING_ROW_ID',code)
assert 'Figura' not in (P/'evidence_register.tex').read_text()
control={r['Control']:r for r in rows('controls_BD.csv')}
assert 'SEKE 2023' in control['E05']['Publicaciones']
assert control['E12']['Estado después de ratificación']=='NUEVOS POSITIVOS = 0'
bib=(P/'references.bib').read_text()
keys=re.findall(r'@\w+\{([^,]+),',bib);assert len(keys)==len(set(keys))==7
assert set(keys)=={'BD'+x for x in expected}
for r in pub:
 entry=re.search(r'@misc\{BD'+r['ID capa']+r',.*?\n\}',bib,re.S).group()
 assert 'doi = {'+r['DOI']+'}' in entry
fingerprints=rows('source_fingerprints.csv');assert len(fingerprints)==7
assert {r['publication_id']:r['doi'] for r in fingerprints}==expected
assert all(re.fullmatch('[0-9a-f]{64}',r['source_pdf_sha256']) for r in fingerprints)
assert next(r for r in fingerprints if r['publication_id']=='P04')['source_pdf_sha256']==(P/'P04_TOSEM_original_sha256.txt').read_text().split()[0]
print(json.dumps({'status':'PASS_BOUNDED_BD','historical':243,'complementary':7,'bibliographic_total':250,'ratified_with_reservations':9,'C02_positive':False,'P04_pending_families':5,'historical_count_delta':0,'new_RQ5_validators':0,'independent_studies_asserted':False},sort_keys=True))
