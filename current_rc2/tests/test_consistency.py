import json,re,unittest
from qcc.pipeline import analyze,rows,jsonread,ROOT,validate
class ScientificConsistency(unittest.TestCase):
 def test_frozen_totals(self):
  coverage,_,_=analyze();self.assertEqual([r['positive_memberships'] for r in coverage],[1683,864,319,743,98])
 def test_incomplete_is_not_empty(self):
  r=rows('data/scopes.csv');pending=[s for s in r if s['scientific_state'] in ['INCOMPLETE','CONTEXT_PROPOSAL_UNAPPLIED']];self.assertEqual(len(pending),628);self.assertTrue(all(s['approved_set_json']=='' for s in pending))
 def test_context_is_not_full_or_negative(self):
  ss=rows('data/scopes.csv');self.assertEqual(sum(s['scientific_state']=='CONTEXT_PROPOSAL_UNAPPLIED' for s in ss),89);self.assertTrue(all(s['completion_basis']=='SCIENTIFIC_APPROVAL_ONLY_NO_OFFICIAL_FULL' for s in ss if s['rq'] in ['RQ3','RQ5']))
 def test_joint_cells_not_marginal_products(self):
  _,_,bb=analyze();self.assertEqual(len(bb),28);self.assertEqual(sum(r['source_items'] for r in bb),383);self.assertTrue(all(r['distinct_publications']==len(set(json.loads(r['paper_ids_json']))) for r in bb))
 def test_multilabel_deduplication(self):
  _,cc,_=analyze();r=next(c for c in cc if c['category_id']=='SYN-RQ3-C0002');self.assertEqual((r['memberships'],r['unique_publications']),(39,22))
 def test_no_private_evidence_columns(self):
  for n in ['items','scopes','memberships','publications']:
   keys=rows('data/'+n+'.csv')[0];self.assertFalse(set(keys)&{'notes','reviewer','decision_rationale','supporting_evidence','source_record_json'})
 def test_local_provenance_and_results(self):self.assertEqual(validate()['validation'],'PASS')
 def test_active_sections(self):
  active=re.findall(r'\\input\{(sections/[^}]+)\}',(ROOT/'paper/main.tex').read_text());self.assertEqual(len(set(active)),9);self.assertTrue(all((ROOT/'paper'/(name+'.tex')).is_file() for name in active))
if __name__=='__main__':unittest.main()
