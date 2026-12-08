"""Presentation preserves scientific units and distinguishes definitions from proposals."""
import json,re,unittest
from qcc.pipeline import ROOT,rows
from qcc.presentation_figures import tree_records,KINDS
from qcc.presentation import calculate,validate
from qcc.bibliography import traceability

class PresentationTests(unittest.TestCase):
    def test_complete_tree_is_exact_frozen_projection(self):
        source=rows('taxonomies/categories.csv');shown=tree_records()
        fields=['rq','axis','category_id','category_version','category_name','definition']
        self.assertEqual({tuple(c[f] for f in fields) for c in source},{tuple(c[f] for f in fields) for c in shown})
        self.assertEqual(len(shown),86)
        self.assertNotIn('model_observability',{c['axis'] for c in shown})
        self.assertTrue(all(c['display_kind']=='provenance' for c in shown if c['axis']=='operationalization_pairing_provenance'))

    def test_compact_tree_preserves_all_axes_without_new_definitions(self):
        full=tree_records();small=tree_records(True)
        self.assertEqual({(c['rq'],c['axis']) for c in full},{(c['rq'],c['axis']) for c in small})
        self.assertEqual(len(small),16)
        self.assertTrue({(c['category_id'],c['category_version']) for c in small}<={ (c['category_id'],c['category_version']) for c in full})

    def test_context_comparator_does_not_expand_corpus(self):
        self.assertEqual(len(rows('data/bibliography/publications.csv')),243)
        self.assertNotIn('CP019',{r['paper_id'] for r in rows('data/bibliography/publications.csv')})
        refs=[r for r in traceability() if r['citation_key']=='Serrano2022Components']
        self.assertTrue(refs)
        self.assertTrue(all(r['paper_id']=='CP019' for r in refs))
        self.assertEqual(validate()['selected_corpus_expansion'],0)

    def test_protocol_codes_are_in_artifact_not_main_prose(self):
        method=(ROOT/'paper/sections/03_methodology.tex').read_text()
        self.assertNotRegex(method,r'QCC-(?:TA|FT|DE)-')
        self.assertIn('initial screening pass',method)
        self.assertIn('independently recorded researcher decisions',method)
        self.assertIn('does not establish independent human extraction',method)
        self.assertIn('independent double extraction',method)
        self.assertTrue((ROOT/'docs/methodology/originals/QCC-DE-1.0.md').is_file())

    def test_disclosure_is_separate_and_review_independence_is_explicit(self):
        main=(ROOT/'paper/main.tex').read_text()
        active=re.findall(r'\\input\{(sections/[^}]+)\}',main)
        text=main+'\n'+'\n'.join((ROOT/'paper'/(name+'.tex')).read_text() for name in active)
        self.assertNotRegex(text,re.compile(r'\b(?:Codex|ChatGPT|OpenAI|generative[ -]AI|AI[ -]assist(?:ed|ance)?|AI (?:coding )?assistant)\b',re.I))
        self.assertNotIn('disclosures/',main)
        threats=(ROOT/'paper/sections/08_threats.tex').read_text()
        self.assertIn(r'\subsection{Screening, Extraction, and Reviewer Validation}',threats)
        self.assertIn('not agreement between two human reviewers',threats)
        self.assertIn('reconciled consensus is not an independent agreement measure',threats.lower())
        disclosure=(ROOT/'paper/disclosures/AI_USE_STATEMENT_DRAFT.md').read_text()
        self.assertIn('REQUIRES RESEARCHER APPROVAL BEFORE SUBMISSION',disclosure)
        self.assertIn('Codex',disclosure)
        self.assertIn('NOT ESTABLISHED',disclosure)
