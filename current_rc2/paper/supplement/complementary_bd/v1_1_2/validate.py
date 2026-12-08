"""Version-specific scientific checks; never regenerate or reseal historical inputs."""
from pathlib import Path
import csv,hashlib,json,importlib.util
P=Path(__file__).resolve().parent
W=P.parents[3]
h=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=lambda p:list(csv.DictReader(p.open(encoding='utf-8',newline='')))
def validate():
 m=json.loads((P/'manifest.json').read_text())
 for n,d in m['files'].items():assert h(P/n)==d,('new-version hash',n)
 for n,d in m['predecessor'].items():assert h(P.with_name('v1_1_1')/n)==d,('preserved predecessor',n)
 for n in ['taxonomies/categories.csv','results/consolidated/v1/categories.csv']:
  assert h(W/n)==m['catalog_sha256'],('canonical catalog',n)
 catalog=rows(W/'results/consolidated/v1/categories.csv')
 a=json.loads((P/'canonical_adoption.json').read_text())
 assert a['historical_v1_equivalence']=='NOT_ASSERTED' and not a['legacy_v1_records_rewritten']
 assert (a['historical_publications'],a['complementary_publications'],a['combined_bibliographic_publications'])==(243,7,250)
 assert (a['positive_RQ2_RQ4_codings'],a['C02_positive'],a['new_implemented_RQ5_checkers'],a['historical_delta'],a['new_case_items_created'])==(9,False,0,0,0)
 assert h(P/'approval_receipt.json')==a['authority_receipt_sha256']==m['authority_receipt_sha256']
 expected={'CASE-01':'SYN-RQ1-C0026','CASE-04':'SYN-RQ1-C0026','CASE-05':'SYN-RQ1-C0029','CASE-07':'SYN-RQ1-C0029'}
 members=rows(P/'rq1_family_memberships.csv');cases=rows(P/'p04_case_status.csv')
 assert len(members)==4 and {r['case_id']:r['category_id'] for r in members}==expected
 assert len({r['membership_id'] for r in members})==4
 definitions={r['category_id']:r for r in a['canonical_categories']}
 for r in members:
  assert r['publication_id']=='P04' and r['rq']=='RQ1' and r['axis']=='phenomenon_family'
  assert r['category_version']=='SA01-staging-definition-1' and r['approval_state']=='APPROVED_COMMUNICATED'
  assert r['approval_receipt_sha256']==a['authority_receipt_sha256'] and r['adoption_record_id']==a['authority_record_id']
  assert r['approval_communication_date']=='2026-12-04' and r['historical_delta']=='0'
  c=[c for c in catalog if c['category_id']==r['category_id']];assert len(c)==1
  c=c[0];assert c['category_version']==r['category_version']
  assert c['definition']==definitions[r['category_id']]['definition']
  assert hashlib.sha256(c['definition'].encode()).hexdigest()==r['category_definition_sha256']
 assert len(cases)==7 and {r['case_id'] for r in cases}=={'CASE-0'+str(i) for i in range(1,8)}
 for r in cases:
  assert r['historical_delta']=='0'
  if r['case_id'] in expected:
   member=next(x for x in members if x['case_id']==r['case_id'])
   assert r['family_approved']=='true' and r['RQ1_BD_approved']=='1' and r['approved_category_id']==expected[r['case_id']]
   for k in ['category_version','category_definition_sha256','source_issue','source_url','P04_locator']:assert r[k]==member[k],k
  else:
   assert r['family_approved']=='false' and r['RQ1_BD_approved']=='0' and not r['approved_category_id'] and not r['category_version'] and not r['category_definition_sha256']
   assert r['family_state']==('PENDING' if r['case_id']=='CASE-06' else 'CONTEXT_ONLY')
 for n in ['publications_BD.csv','codifications_BD.csv','controls_BD.csv','p04_rq1_mappings.csv','source_fingerprints.csv','references.bib','bibliographic_verification.json','evidence_register.tex','P04_TOSEM_original_sha256.txt']:
  assert (P/n).read_bytes()==(P.with_name('v1_1_1')/n).read_bytes(),('unchanged input',n)
 assert len(rows(P/'publications_BD.csv'))==7
 spec=importlib.util.spec_from_file_location('p04table',P/'render_p04_table.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
 assert mod.render()==(P/'p04_family_table.tex').read_text()
 return {'scope':'B+D v1.1.2 only; global gates separately BLOCKED','approved_memberships':4,'CASE-06':'PENDING','historical_delta':0,'status':'PASS'}
if __name__=='__main__':print(json.dumps(validate(),indent=2))
