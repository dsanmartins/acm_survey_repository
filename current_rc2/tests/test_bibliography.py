"""Bibliographic identities, population boundaries, and offline generation contracts."""
import copy,hashlib,unittest
from qcc.bibliography import ROOT,PRIORITY_IDS,readrows,validate,validate_records,render,build_inventory

class BibliographyTests(unittest.TestCase):
    def test_selected_analytical_and_item_populations(self):
        result=validate()
        self.assertEqual((result['selected_publications'],result['analytical_publications'],result['publications_with_rq_items']),(243,242,240))
        self.assertEqual(result['bibtex_records'],len(PRIORITY_IDS))

    def test_duplicate_id_key_and_doi_are_rejected(self):
        original=readrows(ROOT,'data/bibliography/publications.csv')
        for field,message in [('paper_id','DUPLICATE_PUBLICATION_ID'),('bibtex_key','DUPLICATE_BIBTEX_KEY'),('doi','DUPLICATE_DOI_REQUIRES_REVIEW')]:
            with self.subTest(field=field):
                records=copy.deepcopy(original);records[1][field]=records[0][field]
                with self.assertRaisesRegex(AssertionError,message):validate_records(records)

    def test_local_author_and_metadata_supported_book_container(self):
        records={r['paper_id']:r for r in build_inventory()}
        self.assertEqual(records['LC0060']['authors'],'Sánchez, Fernando Betanzo')
        self.assertEqual(records['LC0161']['pages'],'245-271')
        self.assertEqual(records['LC0161']['venue_verification_status'],'LOCAL_METADATA_RECORDED_CONTAINER_NOT_PDF_CONFIRMED')
        entry=render().split('@incollection{LC0161,',1)[1].split('\n}',1)[0]
        self.assertIn('booktitle = {Quantum Computing}',entry)
        self.assertNotIn('requires verification',entry)
        self.assertNotIn('note =',entry)
        self.assertNotIn('Quantum Machine Learning',entry)

    def test_validation_is_read_only_and_render_is_self_contained(self):
        files=[ROOT/'paper/references.bib',*sorted((ROOT/'data/bibliography').glob('*'))]
        before={p:hashlib.sha256(p.read_bytes()).hexdigest() for p in files}
        validate();render()
        self.assertEqual(before,{p:hashlib.sha256(p.read_bytes()).hexdigest() for p in files})
        self.assertEqual({r['paper_id'] for r in build_inventory() if r['bibtex_included']=='YES'},set(PRIORITY_IDS))
