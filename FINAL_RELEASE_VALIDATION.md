# Repository v2.1.0 — validation of corrected public file snapshot

**Current disposition:** Bibliographic metadata redistribution is confirmed by the responsible researcher's declaration (2026-12-07). The corrected repository file snapshot has undergone public numerical/reproduction checks. **GitHub release, historical Git continuity and Zenodo deposit remain for manual author verification.** This report does not assign a new DOI or claim a published version.

## Rights and version consistency

The following four distributed CSVs retain their original bytes and have `CONFIRMED` entries in the active `LICENSE_MATRIX.csv`, with the author declaration identified in `rights_evidence`:

- `data/bibliography/publications.csv`
- `data/publication_page_ranges.csv`
- `data/selected_publications.csv`
- `data/selection/candidates_343.csv`

The active matrix has 100 records: 72 `CONFIRMED` and 28 `EXCEPTION`, without a current `RIGHTS_REVIEW_REQUIRED` record. This is an author-supplied statement of redistributability under applicable conditions, **not independent verification of an institutional agreement**, an assignment of property rights over ordinary facts, or permission to redistribute cited articles. The two historical XLSX companions are excluded; prior license assessments remain preserved under `history/`.

The active README, `CITATION.cff` and `.zenodo.json` identify **Evidence-Traceable Claims: A Survey of Quantum Software Quality Assessment**, repository version **2.1.0**, planned tag **v2.1.0** and the three recorded creators. Earlier versions' DOI identifiers have not been attributed to this version. Scoped CC BY 4.0 for original QCC contributions, MIT for original code, and third-party class/font notices remain unchanged.

## Current reproducibility verification

Checks executed on the extracted repository working copy using **Python 3.13.5**:

| Check | Outcome |
|---|---|
| `make verify` | PASS: original scientific identities, approved numerical outputs, bibliographic composition and complete active SHA-256 manifest |
| `make verify-kappa` | PASS: historical 12-record researcher–automated pilot, kappa = 47/59 |
| `make reproduce` | PASS: reproduced numerical CSV outputs matched approved reference bytes |
| `make composition` | PASS: 243 selected bibliographic records, scientific evidence-group denominators recorded separately |
| `make verify-rc2 OUTPUT_DIR=...` | PASS_CONSOLIDATED_VIEW_V1; 14 consolidated artifacts reconstructed, with documented private-provenance limitations |

The final ZIP has also been checked for CRC and complete manifest membership on fresh extraction; the external ZIP SHA-256 is supplied separately with the distribution. These checks establish bounded reproducibility of the public package, not historical full-workflow certification.

The scientific accounting remains **243 selected bibliographic records**, **242 consolidated selected evidence groups**, **1,554 items**, **5,492 scopes**, **3,700 positive memberships** and **86 categories**. The seven complementary publications are separate from the 243 historical selections; they are not asserted to be independent experiments. The four P04 memberships remain approved, CASE-06 remains pending, and the 58 RQ5 pairing proposals are undecided. No new checks or classifications have been authorized.

No scientific source, figure, underlying CSV, scientific seal, published historical record or original component-license notice was deliberately edited during this repository-documentation repair. The unchanged approved RC2 sources had previously recorded **170 citation groups**, a 1,759-byte immutable section 3.5 and 35/53-page main/supplement deliverables. **This package repair did not recompile or replace those PDFs.** The frozen `current_rc2/` manuscript snapshot retains its historical title; updating the active repository title is documentary and is not represented as recompiling those archived sources.

## Remaining limits and manual release requirements

- Historical full-workflow literal checks, missing private authority/index files, exact Python 3.14.8 certification, context-bibliography discrepancies and prior native runtime observations retain their documented statuses. Successful public numerical tests do not turn those limitations into PASS.
- The user-controlled repository history must be examined before tagging. A read-only GitHub observation on **2026-12-08** returned `main` at commit `599593b4c244e6a549d5d718c1f8a135719b9240`, a root commit with no parents; no GitHub releases were returned. This may mean the original `v2.0.0` ancestry is not currently reachable in the remote. A ZIP cannot restore that ancestry. Investigate the original local clone or backups and the existing historical Zenodo records. Avoid force pushes as a shortcut.
- The author must review the exact final Git tree, commit changes, select/push the tag, create a GitHub release, establish **one** archive routing path to the existing Zenodo concept DOI, and verify the new version DOI and archive hashes after publication. None of these actions are performed by packaging.
- The corrected active SHA-256 manifest describes every distributed file except itself. Historical/scientific manifests are retained and not resealed.

**No git push, force push, tag, GitHub release, Zenodo publication, or new DOI was performed during preparation of this snapshot.**
