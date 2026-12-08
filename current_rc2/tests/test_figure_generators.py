"""Independent CLI execution, deterministic artifacts, and editable-canvas checks."""
import hashlib,json,os,subprocess,sys,tempfile,unittest
from pathlib import Path
from qcc.pipeline import ROOT

class FigureGenerators(unittest.TestCase):
    def test_independent_entrypoints_and_deterministic_outputs(self):
        with tempfile.TemporaryDirectory(prefix='qcc-figure-cli-') as tmp:
            temp=Path(tmp);env=dict(os.environ);env.pop('PYTHONPATH',None)
            for script in ['fig01_study_selection.py','fig02_taxonomy_tree.py','fig03_rq2_bubble.py']:
                for suffix in ['first','second']:
                    command=[sys.executable,str(ROOT/'paper/figures'/script),'--output-dir',str(temp/suffix)]
                    subprocess.run(command,cwd=temp,env=env,check=True,capture_output=True,text=True)
            first=temp/'first';second=temp/'second'
            index=json.loads((first/'taxonomy_views.json').read_text())
            self.assertEqual(len(list(first.glob('*.pdf'))),2+len(index['views']))
            for path in first.iterdir():
                self.assertEqual(hashlib.sha256(path.read_bytes()).digest(),hashlib.sha256((second/path.name).read_bytes()).digest(),path.name)
            source=json.loads((first/'rq2_bubble.provenance.json').read_text())
            self.assertEqual(source['scientific_statistics'],dict(joint_items=383,observed_cells=28,total_items=451,excluded_items=68))
            # A style-only invocation changes the canvas without changing any count or input hash.
            subprocess.run([sys.executable,str(ROOT/'paper/figures/fig03_rq2_bubble.py'),
                '--width','9','--height','10','--font-scale','1.05','--fixed-canvas','--output-dir',str(temp/'custom')],
                cwd=temp,env=env,check=True,capture_output=True,text=True)
            custom=json.loads((temp/'custom/rq2_bubble.provenance.json').read_text())
            self.assertEqual(custom['canvas_inches'],[9.,10.])
            self.assertEqual(custom['scientific_statistics'],source['scientific_statistics'])
            self.assertEqual(custom['inputs'],source['inputs'])
            self.assertNotEqual(custom['output_sha256'],source['output_sha256'])
    def test_selected_output_format(self):
        with tempfile.TemporaryDirectory(prefix='qcc-format-') as tmp:
            subprocess.run([sys.executable,str(ROOT/'paper/figures/fig03_rq2_bubble.py'),
                '--formats','png','--output-dir',tmp],check=True,capture_output=True,text=True)
            self.assertEqual({p.name for p in Path(tmp).iterdir()}, {'rq2_bubble.png','rq2_bubble.provenance.json'})
            self.assertEqual(json.loads((Path(tmp)/'rq2_bubble.provenance.json').read_text())['visualization_parameters']['formats'],['png'])
if __name__=='__main__':unittest.main()
