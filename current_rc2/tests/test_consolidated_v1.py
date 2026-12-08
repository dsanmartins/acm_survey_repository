"""Scenario-A regressions. Historical V5 tests remain unchanged."""
from pathlib import Path
import copy,csv,io,json,shutil,tempfile,unittest,re,hashlib
from qcc.evidence_view import build_view,load_relation,INPUTS,level_payload
from qcc.evidence_tables import render
ROOT=Path(__file__).resolve().parents[1]
class ConsolidatedV1Tests(unittest.TestCase):
    def setUp(self):self.rule=load_relation(ROOT)
    def build(self):return build_view(ROOT,self.rule)
    def rows(self,data,name):return list(csv.DictReader(io.StringIO(data[name].decode())))
    def test_authorized_counts_and_bibliographic_inventory(self):
        d=self.build();s=json.loads(d['summary.json'])
        self.assertEqual([s[k] for k in ['bibliographic_selected','bibliographic_analytical','bibliographic_item_bearing','selected_evidence_groups','analytical_evidence_groups','item_bearing_evidence_groups']], [243,242,240,242,241,239])
        self.assertEqual([s[k] for k in ['items','scopes','memberships','categories','figure4_cells','figure4_items']],[1554,5492,3700,86,28,381])
        self.assertEqual(d['bibliographic_records.csv'],(ROOT/'data/bibliography/publications.csv').read_bytes())
        b={r['paper_id']:r for r in self.rows(d,'bibliographic_records.csv')}
        self.assertEqual(b['LC0173']['doi'],'10.1145/3691621.3694959');self.assertEqual(b['LC0174']['doi'],'10.1145/3695750.3695823')
    def test_exact_source_rows_and_no_transferred_memberships(self):
        d=self.build()
        for name in ['items','scopes','memberships']:
            with (ROOT/'data'/f'{name}.csv').open() as f:raw=list(csv.DictReader(f))
            self.assertEqual(self.rows(d,name+'.csv'),[r for r in raw if r['paper_id']!='LC0174'])
        self.assertEqual(d['categories.csv'],(ROOT/'taxonomies/categories.csv').read_bytes())
    def test_only_the_authorized_group_and_four_aliases(self):
        d=self.build();groups=self.rows(d,'evidence_groups.csv');aliases=self.rows(d,'item_correspondence.csv')
        self.assertEqual([json.loads(r['manifestations_json']) for r in groups if len(json.loads(r['manifestations_json']))>1],[['LC0173','LC0174']])
        self.assertTrue(all(r['independent_study_asserted']=='False' for r in groups))
        self.assertEqual(sum(r['original_item_id']!=r['representative_item_id'] for r in aliases),4)
    def test_original_scope_differences_remain_traceable(self):
        r=self.rows(self.build(),'scope_correspondence.csv')
        differences=[s for s in r if s['alternative_state']!=s['representative_state']]
        self.assertEqual(len(differences),2)
        self.assertTrue(all(s['alternative_state']=='INCOMPLETE' for s in differences))
        self.assertTrue(all(s['memberships_transferred']=='False' for s in r))
    def test_no_eligibility_change_allowed(self):
        self.rule['excluded_records']=['LC0174']
        with self.assertRaisesRegex(AssertionError,'NO_ELIGIBILITY_CHANGE'):self.build()
    def test_other_pair_rejected(self):
        self.rule['alternative']='LC0179'
        with self.assertRaisesRegex(AssertionError,'ONLY_AUTHORIZED_PAIR'):self.build()
    def test_activation_authority_required(self):
        self.rule['activation_authorized']=False
        with self.assertRaisesRegex(AssertionError,'ACTIVATION_AUTHORITY_REQUIRED'):self.build()
    def test_missing_scientific_seal_rejected(self):
        del self.rule['frozen_input_sha256']['data/memberships.csv']
        with self.assertRaisesRegex(AssertionError,'COMPLETE_FROZEN_INPUT_SCOPE'):self.build()
    def test_independent_minimal_reproduction_and_tamper_detection(self):
        cache=ROOT/'.cache/consolidated_v1';cache.mkdir(exist_ok=True)
        with tempfile.TemporaryDirectory(dir=cache) as temp:
            root=Path(temp)
            for name in INPUTS:
                (root/name).parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(ROOT/name,root/name)
            self.assertEqual(build_view(root,self.rule),self.build())
            with (root/'data/memberships.csv').open('ab') as f:f.write(b'\n')
            with self.assertRaisesRegex(AssertionError,'FROZEN_INPUT_CHANGED'):build_view(root,self.rule)
    def test_reproducibility_and_tables(self):
        self.assertEqual(self.build(),self.build())
        for name,text in render(self.build()).items():self.assertEqual((ROOT/name).read_text(),text)
    def test_marginals_and_unchanged_other_rqs(self):
        c={r['rq']:r for r in self.rows(self.build(),'coverage.csv')}
        self.assertEqual([c['RQ3'][k] for k in ['items','evidence_groups','memberships']],['197','140','319'])
        self.assertEqual([c['RQ5'][k] for k in ['items','evidence_groups','memberships','incomplete','context']],['47','39','98','3','89'])
        l=level_payload(ROOT,self.rule);self.assertEqual([x['items'] for x in l['levels']],[16,8,6]);self.assertEqual(l['scoped_nonpositive'],419)
    def test_protected_ai_section(self):
        g=json.loads((ROOT/'docs/phase3_3_preparation/section_3_5_guard.json').read_text());text=(ROOT/g['path']).read_text()
        s=re.search(r'\\subsection\{AI-assisted research activities and researcher oversight\}.*?(?=\\subsection\{)',text,re.S)[0]
        self.assertEqual(len(s.encode()),1759);self.assertEqual(hashlib.sha256(s.encode()).hexdigest(),g['sha256'])
        self.assertEqual(re.findall(r'\\subsection\{([^}]+)\}',text),g['subsections'])
if __name__=='__main__':unittest.main(verbosity=2)
