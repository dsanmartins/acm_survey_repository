"""Scientific identity, complete pagination, semantic styling, and reproducible F2 exports."""
import collections,hashlib,json,os,re,subprocess,sys,tempfile,unittest
from pathlib import Path
from qcc.figure_data import tree_records,KINDS,taxonomy_context
from qcc.pipeline import ROOT

class TaxonomyBands(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.temp=tempfile.TemporaryDirectory(prefix='qcc-taxonomy-test-');cls.directory=Path(cls.temp.name)
        cls.env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1');cls.env.pop('PYTHONPATH',None)
        cls.run_generator(cls.directory/'first')
        cls.first=cls.directory/'first'
        cls.index=json.loads((cls.first/'taxonomy_views.json').read_text())

    @classmethod
    def tearDownClass(cls):cls.temp.cleanup()

    @classmethod
    def run_generator(cls,out,*args):
        subprocess.run([sys.executable,str(ROOT/'paper/figures/fig02_taxonomy_tree.py'),'--output-dir',str(out),*args],
            cwd=cls.directory,env=cls.env,check=True,capture_output=True,text=True)

    def provenance(self,stem):return json.loads((self.first/(stem+'.provenance.json')).read_text())

    def test_complete_projection_preserves_exact_identity_and_definitions(self):
        expected={c['category_id']:c for c in tree_records()}
        complete=self.provenance('taxonomy_complete')['display_records']
        self.assertEqual(len(complete),86)
        for c in complete:
            original=expected[c['category_id']]
            for key in ['category_version','rq','axis','definition','display_kind']:self.assertEqual(c[key],original[key])
            self.assertEqual(c['canonical_label'],original['category_name'])
            self.assertEqual(c['presentation_label'],original['category_name'])
        domain_panels=[v for v in self.index['views'] if v['stem'].startswith('taxonomy_rq')]
        occurrences=collections.Counter(c for v in domain_panels for c in v['category_ids'])
        self.assertEqual(occurrences,collections.Counter(expected.keys()))
        self.assertTrue(any('_page2' in v['stem'] for v in domain_panels))
        # Fifteen original techniques, with no invented family parents.
        techniques=[c for v in domain_panels for c in self.provenance(v['stem'])['display_records'] if c['axis']=='technique_family']
        self.assertEqual(len(techniques),15)

    def test_examples_aliases_and_kind_labels_retain_authority(self):
        main=self.provenance('integrated_taxonomy')
        self.assertEqual(len(main['display_records']),16)
        self.assertEqual(len(main['domain_to_rq']),5)
        for c in main['display_records']:
            self.assertEqual(c['display_kind'],KINDS.get(c['axis'],'taxonomy'))
            norm=lambda s:re.sub('[^a-z0-9]','',s.lower())
            self.assertEqual(norm(c['presentation_label']),norm(c['canonical_label']))
        origin=next(c for c in main['display_records'] if c['axis']=='origin')
        self.assertEqual(origin['category_id'],'SYN-RQ1-C0010')
        self.assertEqual(origin['display_kind'],'taxonomy')
        context=main['scientific_context'];self.assertEqual(context,taxonomy_context())
        self.assertEqual((context['incomplete']['RQ1'],context['incomplete']['RQ3'],context['incomplete']['RQ5'],
            context['observability_proposals'],context['pairing_proposals'],context['undecided_pairings']),(422,114,3,47,42,58))

    def test_layout_readability_and_color_semantics_are_consistent(self):
        colors=self.provenance('integrated_taxonomy')['visualization_parameters']['colors']
        for v in self.index['views']:
            meta=self.provenance(v['stem'])
            self.assertEqual(meta['visualization_parameters']['colors'],colors)
            self.assertGreaterEqual(meta['layout_validation']['minimum_category_font_points'],10)
            self.assertEqual(meta['layout_validation']['text_overlap'],0)
            self.assertEqual(meta['layout_validation']['text_overflow'],0)
            for ext in ['pdf','svg','png']:
                p=self.first/(v['stem']+'.'+ext)
                self.assertEqual(hashlib.sha256(p.read_bytes()).hexdigest(),meta['output_sha256'][p.name])

    def test_axis_words_are_intact_and_pagination_preserves_whole_axes(self):
        import xml.etree.ElementTree as ET
        svg=ET.parse(self.first/'taxonomy_rq3.svg')
        labels=[''.join(node.itertext()) for node in svg.iter() if node.tag.endswith('}text')]
        self.assertTrue(any('Representation' in label for label in labels))
        self.assertFalse(any('Representatio' in label.split() for label in labels))
        panels=[v for v in self.index['views'] if v['stem'].startswith('taxonomy_rq')]
        self.assertEqual(len(panels),6)
        axis_pages=collections.defaultdict(set)
        for panel in panels:
            for record in self.provenance(panel['stem'])['display_records']:
                axis_pages[(record['rq'],record['axis'])].add(panel['stem'])
        self.assertTrue(all(len(pages)==1 for pages in axis_pages.values()))

    def test_independent_exports_are_repeatable_and_customizable(self):
        second=self.directory/'second';self.run_generator(second)
        self.assertEqual({p.name for p in self.first.iterdir()},{p.name for p in second.iterdir()})
        for p in self.first.iterdir():self.assertEqual(p.read_bytes(),(second/p.name).read_bytes(),p.name)
        out=self.directory/'custom';self.run_generator(out,'--view','compact','--width','9','--formats','png','--fixed-canvas')
        self.assertEqual({p.name for p in out.iterdir()},{'integrated_taxonomy.png','integrated_taxonomy.provenance.json'})
        meta=json.loads((out/'integrated_taxonomy.provenance.json').read_text())
        self.assertEqual(meta['canvas_inches'][0],9.)
        self.assertEqual(meta['inputs'],self.provenance('integrated_taxonomy')['inputs'])
        self.assertEqual(meta['scientific_context'],taxonomy_context())
