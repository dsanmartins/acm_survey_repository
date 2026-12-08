"""Checks method accounting against record-level identities and historical seals."""
import unittest
from qcc.methodology import validate
class MethodologyTests(unittest.TestCase):
 def test_selection_and_inventory_are_distinct(self):
  result=validate()
  self.assertEqual((result['candidates'],result['selected_publications'],result['public_publications']),(343,243,242))
 def test_exact_queries_and_unresolved_records(self):
  result=validate()
  self.assertEqual(result['queries'],8)
  self.assertEqual(result['unresolved_ft'],1)
  self.assertEqual(result['retrieval_or_identity_exceptions'],3)
