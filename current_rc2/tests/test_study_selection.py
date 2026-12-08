"""Focused F1 accounting, distinct decision states, orthogonal geometry and exports."""
import copy,importlib.util,json,os,subprocess,sys,tempfile,unittest
from pathlib import Path
from qcc.effective_screening import selection_payload,SELECTION_INPUTS
from qcc.pipeline import ROOT
SPEC=importlib.util.spec_from_file_location('selection_figure',ROOT/'paper/figures/fig01_study_selection.py')
F1=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(F1)

class StudySelection(unittest.TestCase):
    def test_recorded_accounting_and_analytical_populations(self):
        d=selection_payload();self.assertTrue(F1.validate_accounting(d)['all_passed'])
        self.assertEqual((d['primary_occurrences'],d['primary_duplicates'],d['primary_records']),(508,188,320))
        self.assertEqual((d['s4_occurrences'],d['s4_duplicates'],d['s4_unique'],d['s4_overlap'],d['s4_additions']),(41,15,26,3,23))
        self.assertEqual((d['retrieved_occurrences'],d['duplicate_occurrences'],d['candidates']),(549,206,343))
        self.assertEqual(d['ta'],{'INCLUDE':255,'EXCLUDE':87,'UNCERTAIN':1})
        self.assertEqual((d['fulltext_input'],d['assessed'],d['pilot'],d['main_assessed']),(256,253,12,241))
        self.assertEqual(d['ft'],{'INCLUDE':243,'EXCLUDE':10,'UNCERTAIN':0,'NO_DECISION':3})
        self.assertEqual((d['retrieval']['NOT_FOUND'],d['retrieval']['BIBLIOGRAPHIC_ISSUE']),(2,1))
        self.assertEqual((d['selected'],d['inventory'],d['item_publications']),(243,242,240))
        self.assertEqual((d['held_ids'],d['no_item_ids']),(['LC0193'],['LC0234','LC0299']))
        bad=copy.deepcopy(d);bad['ft']['EXCLUDE']+=1
        with self.assertRaisesRegex(AssertionError,'SELECTION_ACCOUNTING_MISMATCH'):F1.validate_accounting(bad)

    def test_effective_exclusions_and_postselection_coverage_are_distinct(self):
        nodes=F1.node_content(selection_payload())
        self.assertEqual(nodes['ft_excluded']['title'],'Excluded: 10')
        self.assertIn('LC0297: E8',nodes['ft_excluded']['detail'])
        self.assertNotIn('ft_unresolved',nodes)
        self.assertEqual(nodes['retrieval']['kind'],'exception')
        self.assertIn('No eligibility decision',nodes['retrieval']['detail'])
        self.assertIn('Not additional eligibility exclusions',nodes['analysis']['detail'])
        borders=F1.STYLE['kind_borders']
        self.assertEqual(len({str(borders[k]) for k in ['excluded','unresolved','exception']}),3)
        text=' '.join(n['title']+' '+n['detail'] for n in nodes.values())
        self.assertNotIn('primary studies',text);self.assertNotIn('independent studies',text)

    def test_search_joins_are_symmetric_and_all_routes_are_orthogonal(self):
        self.assertEqual(F1.validate_geometry(F1.STYLE)['unjoined_crossings'],0)
        routes={r['name']:r['points'] for r in F1.STYLE['routes']}
        left=routes['primary_join'];right=routes['supplementary_join']
        self.assertEqual(left[-1],right[-1]);self.assertEqual(left[0][1],right[0][1])
        self.assertAlmostEqual(left[-1][0]-left[0][0],right[0][0]-right[-1][0])
        for route in routes.values():
            for a,b in zip(route,route[1:]):self.assertTrue(a[0]==b[0] or a[1]==b[1])

    def test_invalid_diagonals_crossings_and_box_intersections_are_rejected(self):
        cases=[([(1.5,2.4),(1.6,2.5)],'DIAGONAL_CONNECTOR'),
               ([(1.5,2.49),(6.,2.49)],'UNJOINED_CONNECTOR_CROSSING'),
               ([(2.2,1.8),(2.2,2.2)],'CONNECTOR_THROUGH_BOX')]
        for points,message in cases:
            style=copy.deepcopy(F1.STYLE);style['routes'].append(dict(name='invalid',points=points))
            with self.subTest(message=message),self.assertRaisesRegex(AssertionError,message):F1.validate_geometry(style)

    def test_independent_exports_repeat_and_style_changes_preserve_statistics(self):
        with tempfile.TemporaryDirectory(prefix='qcc-selection-test-') as tmp:
            directory=Path(tmp);env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1');env.pop('PYTHONPATH',None)
            def run(subdir,*args):
                out=directory/subdir
                subprocess.run([sys.executable,str(ROOT/'paper/figures/fig01_study_selection.py'),'--output-dir',str(out),*args],
                    cwd=directory,env=env,check=True,capture_output=True,text=True)
                return out
            a=run('a');b=run('b')
            self.assertEqual({p.name for p in a.iterdir()},{'study_selection.pdf','study_selection.svg','study_selection.png','study_selection.provenance.json'})
            for p in a.iterdir():self.assertEqual(p.read_bytes(),(b/p.name).read_bytes(),p.name)
            meta=json.loads((a/'study_selection.provenance.json').read_text())
            self.assertEqual(meta['scientific_statistics'],selection_payload())
            self.assertEqual(set(meta['inputs']),set(SELECTION_INPUTS))
            self.assertFalse(meta['independent_studies_consolidated'])
            self.assertEqual(meta['text_validation'],{'label_overlap':0,'panel_overflow':0})
            custom=run('custom','--width','9','--height','8.5','--formats','png','--fixed-canvas')
            self.assertEqual({p.name for p in custom.iterdir()},{'study_selection.png','study_selection.provenance.json'})
            changed=json.loads((custom/'study_selection.provenance.json').read_text())
            self.assertEqual(changed['scientific_statistics'],meta['scientific_statistics'])
            self.assertEqual(changed['inputs'],meta['inputs'])
            self.assertEqual(changed['canvas_inches'],[9.,8.5])
