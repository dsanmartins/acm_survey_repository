"""Checks counting units, pending context, exact questions, and Results traceability."""
import collections,csv,hashlib,json,re,unittest
from qcc.pipeline import ROOT,rows
from qcc.results_tables import calculate,validate
from qcc.bibliography import traceability

class ResultsTablesTests(unittest.TestCase):
    def test_pending_context_is_not_negative_or_approved(self):
        outputs=calculate();scope_rows=list(csv.DictReader(outputs['results/results_axis_coverage.csv'].splitlines()))
        rq5=[r for r in scope_rows if r['rq']=='RQ5']
        self.assertEqual(sum(int(r['positive']) for r in rq5),96)
        self.assertEqual(sum(int(r['scoped_empty']) for r in rq5),0)
        self.assertEqual(sum(int(r['unapplied_context']) for r in rq5),89)
        self.assertEqual(sum(int(r['incomplete']) for r in rq5),3)
        self.assertEqual({r['axis']:int(r['unapplied_context']) for r in rq5 if int(r['unapplied_context'])},{'model_observability':47,'operationalization_pairing_provenance':42})

    def test_multilabel_support_and_full_inventory_denominators(self):
        support=json.loads(calculate()['results/results_table_support.json'])
        model=next(r for r in support['rq3_representations'] if r['category_id']=='SYN-RQ3-C0002')
        self.assertEqual((model['unique_items'],model['unique_publications'],model['item_denominator'],model['publication_denominator']),(39,22,197,140))
        required=next(r for r in support['rq5_candidates'] if r['category_id']=='SYN-RQ5-C0006')
        runtime=next(r for r in support['rq5_candidates'] if r['category_id']=='SYN-RQ5-C0007')
        self.assertTrue(set(runtime['item_ids'])<set(required['item_ids']))
        self.assertEqual((len(required['item_ids']),len(runtime['item_ids'])),(45,2))

    def test_exact_questions_and_scientific_citation_locators(self):
        rq=(ROOT/'docs/methodology/research_questions_verbatim.md').read_text()
        questions=re.findall(r'### RQ[1-5].*?\n\n(.*?)(?=\n\n|$)',rq,re.S)
        results=(ROOT/'paper/sections/05_results.tex').read_text()
        self.assertEqual(len(questions),5)
        for q in questions:self.assertIn(q,results)
        cited=[r for r in traceability() if r['section'] in ['paper/sections/05_results.tex','paper/tables/verdict_mechanisms.tex']]
        self.assertTrue(cited)
        self.assertTrue(all('REUSED_FROZEN_SCIENTIFIC_ITEM_EVIDENCE' in r['support_basis'] and r['paper_id']+'-RQ' in r['claim_support_locator'] for r in cited))

    def test_checking_tables_does_not_rewrite_inputs_or_outputs(self):
        manifest=json.loads((ROOT/'data/provenance/input_hashes.json').read_text())
        names=list(manifest)+list(calculate())
        before={name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names}
        result=validate();self.assertEqual(result['generated_latex_tables'],7)
        self.assertEqual(before,{name:hashlib.sha256((ROOT/name).read_bytes()).hexdigest() for name in names})
