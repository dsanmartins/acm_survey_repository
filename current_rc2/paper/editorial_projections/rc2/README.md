# QCC_RC2 — formatting-only projection

Entry: `paper/main_rc2.tex`. All RC1 section files remain byte-identical, including the approved §§3.4/5.1 corrections. Scientific B+D v1.1.2 and supplement e2 are unchanged. The official reference block and title/page styles are restored. The acmart-documented page-break penalties are lowered to 1000 to retain 35 pages without changing typography or science.

Submission assessment remains **BLOCKED** for final disposition of the incomplete unassigned-publication reference output. The public numeric month setter uses 0 to select no month in the unchanged class switch; this is implementation-tested, not a verified publisher submission convention. Do not supply fictitious identifiers or infer acceptance. Printed author state SP is retained via public `texorpdfstring`, with an empty PDF alternative to prevent hyperxmp mixing that state into the corresponding author's contact. The old internal-parser hook is removed.

See the five RC2 reports and exact change patch. Historical gates remain separate and unchanged.
