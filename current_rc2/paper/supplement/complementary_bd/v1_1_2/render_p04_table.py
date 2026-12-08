"""Render only the new complementary P04 table; default output is stdout."""
from pathlib import Path
import csv,sys,argparse
P=Path(__file__).resolve().parent
WIDTHS=(.19,.28,.26,.20)
DISPLAY={
 'CASE-01':('Parametrisation','PennyLane issue 900','Non-differentiable tensor argument produces a reported execution error on a plugin device.'),
 'CASE-04':('Optimisation','TensorFlow Quantum issue 321','Incompatible parameters or tensor shapes in TensorFlow/Cirq use; no confirmed internal TFQ defect.'),
 'CASE-05':('Quantum circuit','TensorFlow Quantum issue 176','Missing initial Hadamard preparation and a different circuit passed to Sample; construction/input error, not a confirmed internal TFQ defect.'),
 'CASE-06':('Measurement','TensorFlow Quantum issue 235','Reported simulator discrepancy increases with circuit size; possible qsim mismatch does not establish an underlying stability mechanism.'),
 'CASE-07':('GPU','Qiskit Aer issue 1647','Fused unitary exceeds the allocated GPU matrix buffer and causes a segfault; software integration/sizing scope.')}
LABELS={'SYN-RQ1-C0026':'Program, state, or dependency consistency problem (C0026).','SYN-RQ1-C0029':'Structural, design, representation, or integration adequacy problem (C0029).'}
def render():
 with (P/'p04_case_status.csv').open(encoding='utf-8',newline='') as f:rows=list(csv.DictReader(f))
 shown=[r for r in rows if r['illustrative_record']=='1'];approved=sum(r['family_approved']=='true' for r in shown);pending=sum(r['family_state']=='PENDING' for r in shown)
 assert len(shown)==5 and approved==4 and pending==1
 spec=''.join(r'>{\raggedright\arraybackslash}p{'+str(x)+r'\linewidth}' for x in WIDTHS)
 s=[r'\begin{longtable}{@{}'+spec+r'@{}}',r'\caption{Illustrative P04 reports: four approved complementary RQ1 family assignments and one pending case; historical counts unchanged.}\label{tab:bd-rq1-cases}\\',r'\toprule',r'Architectural category & Repository evidence and reported manifestation & Complementary family and decision & TOSEM localizer\\',r'\midrule\endfirsthead',r'\multicolumn{4}{l}{\emph{Table continued}}\\\toprule',r'Architectural category & Repository evidence and reported manifestation & Complementary family and decision & TOSEM localizer\\\midrule\endhead']
 for r in shown:
  case=r['case_id'];kind,issue,text=DISPLAY[case]
  family=(r'\textbf{Approved:} '+LABELS[r['approved_category_id']]) if r['family_approved']=='true' else r'\textbf{Pending: no approved family.} C0027 remains an unratified proposal; no automatic substitute.'
  locator=r['P04_locator'].replace('–','--').replace('pp. ',r'pp.~').replace('p. ',r'p.~').replace('Table ',r'Table~')
  s.append(case+': '+kind+' & '+r'\href{'+r['source_url']+'}{'+issue+'}: '+text+' & '+family+' & '+locator+r'\\')
 s += [r'\bottomrule',r'\end{longtable}']
 return '\n'.join(s)+'\n'
if __name__=='__main__':
 parser=argparse.ArgumentParser();parser.add_argument('--output',type=Path);args=parser.parse_args();text=render()
 if args.output:args.output.write_text(text)
 else:sys.stdout.write(text)
