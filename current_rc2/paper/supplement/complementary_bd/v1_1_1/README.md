# Complementary B+D v1.1.1 — final bibliographic correction

The December 4, 2026 integration remains in place. The researcher subsequently authorized completion of the seven bibliographic records and read-only publisher/DOI/arXiv verification. `references.bib` now contains complete author lists as documented by the sources, four journal articles, two conference papers and one arXiv preprint. Initials used by the publications are not expanded without evidence. `bibliographic_verification.json` records source URLs, verified fields, corroboration and unresolved metadata qualifications.

P04's canonical reference is the ACM TOSEM article, 35(9), Article 291, 30 pages, DOI 10.1145/3788677. The related author version is [arXiv:2502.08739v3](https://arxiv.org/abs/2502.08739v3), January 20, 2026. The publisher's online date (August 21) and September issue date are different events. The preprint and editorial titles differ; no complete textual comparison is claimed. P03 retains its editorial DOI and the supplied author-version provenance; no literal match with the final layout is asserted. P08 metadata are corroborated by the authors' university register, author-lab notice and bibliography; the publisher page was inaccessible to the browsing tool.

P06 extends *Automatic Diagnosis of Quantum Software Bug-Fix Motifs* (SEKE 2023, LC0070). That paper itself names its framework Q-Diff. This naming overlap must not confuse it with *QDiff: Differential Testing of Quantum Software Stacks* (ASE 2021, LC0214), a distinct work. The original CSV dependency tokens and historical decisions remain unchanged.

The supplement includes `section.tex` and `evidence_register.tex`; Tables S20–S23 form the separate layer. The main article retains the project acmart class, and the full supplement retains its landscape article wrapper. 243 historical + 7 complementary = 250 bibliographic records, always separated; 250 is never a historical denominator or a count of independent experiments. P01/P02 share 4-BScNov N=109; the contradictory p-value is unused. P03/P08/LC0142 share tool lineage. P04's 133 GitHub issues and 52 interview reports remain separate. Five illustrative P04 family proposals await specific ratification and remain uncounted. P07's 143/144 mutant scenarios remain distinct. Nine RQ2–RQ4 codings retain reservations; C02 is contextual. No implemented RQ5 checker is added. P05 already equals LC0148; P09–P10 are comparators, P11–P13 contextual, and P14–P15 unincorporated.

The supplied CSV files and source-PDF fingerprints are unchanged. Fingerprints are supplied provenance, not a claim that the absent PDFs have been independently rechecked. P04 family recommendations and the current full validation report are kept with the final correction report; no classification is promoted by this editorial change.

## Validation versions

`manifest.json` and `validation.py` are **preserved earlier-integration artifacts**, not rewritten to make the corrected bibliography pass. The earlier validator fails against the current authorized editorial changes and still passes against its complete previous review ZIP. This expected version mismatch is explicitly reported.

Run the new, separate final check from any working directory:

```sh
python3 -B paper/supplement/complementary_bd/v1_1_1/final_validation.py
```

It checks the immutable inputs against the unchanged earlier manifest, the 243+7 counting boundary, nine reserved codings, contextual C02, five pending P04 proposals, DOI identities, full author-list sizes, entry types, version link, and the SEKE/ASE naming distinction. It does not replace or bypass any historical global validator. The final delivery manifest records artifact hashes for manual review; it is not a scientific authority. Global legacy checks and the pinned-interpreter limitation remain documented separately.

The source-review ZIP excludes third-party full texts, private archives, raw exports, the internal workbook, Git history and operating handoffs. It is prepared for local review, not public distribution approval. No commits, pushes, releases or remote publication occur in this correction.
