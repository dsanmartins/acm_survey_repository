"""Subsequent authorized LC0297/E8 overlay; historical screening remains separate."""
import copy,hashlib,json,subprocess,sys,unittest
from pathlib import Path
from qcc import effective_screening as es
from qcc.methodology import validate as historical_validate
from qcc.figure_data import selection_payload as historical_payload

class EffectiveScreening(unittest.TestCase):
    def test_historical_and_effective_populations_remain_distinct(self):
        self.assertEqual(historical_validate()['unresolved_ft'],1)
        self.assertEqual(historical_payload()['ft'],{'INCLUDE':243,'EXCLUDE':9,'UNCERTAIN':1,'NO_DECISION':3})
        result=es.validate();self.assertEqual(result['effective'],dict(INCLUDE=243,EXCLUDE=10,UNCERTAIN=0,retrieval_identity_exceptions=3,total=256))
        self.assertEqual(result['main_ft'],dict(INCLUDE=234,EXCLUDE=7,UNCERTAIN=0,total=241))
        self.assertEqual((result['selected_publications'],result['analytical_publications'],result['item_bearing_publications']),(243,242,240))

    def test_exactly_two_original_cells_change_and_no_other_row_changes(self):
        historical,event=es.check_authorities();effective=es.derive(historical,event)
        diffs=[(a['paper_id'],k,a[k],b[k]) for a,b in zip(historical,effective) for k in a if a[k]!=b[k]]
        self.assertEqual(diffs,[('LC0297','ft_decision','UNCERTAIN','EXCLUDE'),('LC0297','ft_primary_exclusion_code','','E8')])
        for old,new in zip(historical,effective):
            if old['paper_id']!='LC0297':self.assertEqual(old,{k:new[k] for k in old})
        target=next(r for r in effective if r['paper_id']=='LC0297')
        self.assertEqual((target['historical_ft_decision'],target['screening_date'],target['protocol_version'],target['final_source_layer']),('UNCERTAIN','2026-10-09','QCC-FT-1.1','BATCH_04_FINAL'))
        self.assertEqual(target['effective_amendment'],'QCC-FT-1.1-ADD-01')

    def test_other_negative_ft_i2_records_keep_specific_reasons(self):
        effective=es.readrows(es.ROOT,es.EFFECTIVE)
        others={r['paper_id']:r['ft_primary_exclusion_code'] for r in effective if r['ft_i2']=='NO' and r['paper_id']!='LC0297'}
        self.assertEqual(others,{'LC0030':'E3','LC0156':'E3','LC0186':'E4','LC0282':'E6','LC0314':'E3'})
        self.assertEqual(sum(r['ft_primary_exclusion_code']=='E8' for r in effective),1)

    def test_unapproved_targets_codes_and_unclear_evidence_are_rejected(self):
        historical,event=es.check_authorities()
        for field,value in [('paper_id','LC0186'),('authority','AUTOMATIC'),('primary_exclusion_code','E3'),('amendment','QCC-FT-1.2')]:
            bad=dict(event);bad[field]=value
            with self.subTest(field=field),self.assertRaisesRegex(AssertionError,'UNAUTHORIZED_RESOLUTION_EVENT'):es.derive(historical,bad)
        bad_rows=copy.deepcopy(historical);row=next(r for r in bad_rows if r['paper_id']=='LC0297');row['ft_i2']='UNCLEAR'
        bad_event=dict(event,historical_public_row_sha256=es.row_digest(row))
        with self.assertRaises(AssertionError):es.derive(bad_rows,bad_event)

    def test_effective_materialization_is_byte_exact_and_validation_is_read_only(self):
        outputs,_=es.material();second,_=es.material();self.assertEqual(outputs,second)
        names=list(outputs)+list(es.load(es.ROOT,es.BUNDLE+'/protected_before.json'))
        before={n:hashlib.sha256((es.ROOT/n).read_bytes()).hexdigest() for n in names}
        result=subprocess.run([sys.executable,'-m','qcc.effective_screening','--check'],cwd=es.ROOT,capture_output=True,text=True,check=True)
        self.assertEqual(json.loads(result.stdout)['status'],'PASS')
        self.assertEqual(before,{n:hashlib.sha256((es.ROOT/n).read_bytes()).hexdigest() for n in names})
        for name,raw in outputs.items():self.assertEqual((es.ROOT/name).read_bytes(),raw)

    def test_paired_read_mismatch_classification_never_repairs(self):
        import tempfile
        from types import SimpleNamespace
        from unittest.mock import patch
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp);target=root/'simulated.bin';target.write_bytes(b'buffered bytes')
            expected=es.digest(b'authoritative bytes')
            cases=[(b'authoritative bytes',0,'BUFFERED_DIRECT_IO_DIVERGENCE'),
                   (b'other direct bytes',0,'PROTECTED_FILE_READ_PATH_INTEGRITY_UNRESOLVED'),
                   (b'buffered bytes',0,'POSSIBLE_PERSISTENT_CONTENT_CHANGE'),
                   (b'',1,'PROTECTED_DIRECT_IO_UNAVAILABLE_STOP')]
            for direct,status,classification in cases:
                with self.subTest(classification=classification),patch.object(es.subprocess,'run',return_value=SimpleNamespace(stdout=direct,stderr=b'unsupported' if status else b'',returncode=status)):
                    with self.assertRaisesRegex(AssertionError,classification):es.pinned(root,target.name,expected)
                self.assertEqual(target.read_bytes(),b'buffered bytes')

    def test_selected_ids_and_rq_inputs_exclude_lc0297(self):
        historical,event=es.check_authorities();effective=es.derive(historical,event)
        selected=lambda rr:{r['paper_id'] for r in rr if r['ft_decision']=='INCLUDE'}
        self.assertEqual(selected(historical),selected(effective));self.assertEqual(len(selected(effective)),243)
        self.assertNotIn('LC0297',selected(effective))
        for name in ['data/items.csv','data/scopes.csv','data/memberships.csv','data/claim_links.csv','data/rq5_item_references.csv']:
            self.assertNotIn('LC0297',(es.ROOT/name).read_text())
