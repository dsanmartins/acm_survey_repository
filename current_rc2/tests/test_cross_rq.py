import copy,unittest
from unittest.mock import patch
from qcc import cross_rq
class CrossRQEvidence(unittest.TestCase):
 def test_claim_provenance(self):self.assertEqual(cross_rq.validate()['editorial_claims'],18)
 def test_stored_reference_cannot_be_promoted_to_approval(self):
  original=cross_rq.rows
  def changed(root,name):
   rr=original(root,name)
   if name.endswith('CROSS_RQ_CLAIM_EVIDENCE_MATRIX.csv'):
    rr=copy.deepcopy(rr);next(r for r in rr if r['relationship_type']=='C')['relationship_type']='B'
   return rr
  with patch.object(cross_rq,'rows',side_effect=changed):
   with self.assertRaisesRegex(AssertionError,'APPROVED_ITEM_LINK_AUTHORITY_REQUIRED'):cross_rq.validate()
