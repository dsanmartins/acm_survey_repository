# GitHub and Zenodo — manual checklist for v2.1.0

**Author-approved repository version: 2.1.0. Planned GitHub tag: v2.1.0.**

**Metadata redistribution: CLOSED ON THE BASIS OF THE RESPONSIBLE RESEARCHER'S DECLARATION (2026-12-07).** All four active CSV entries are CONFIRMED and their underlying scientific bytes remain unchanged. This records author-confirmed redistribution under applicable sharing conditions, not an independent audit of provider contracts. Before any release, the authors must review repository integrity and historical commit/tag continuity, the current manifest, test results, the exact archive, and Zenodo ownership/routing.

**All Git and publication actions below remain for the authors.** Use only the contents of the extracted repository root (`01_REPOSITORIO/`) as the public repository tree. Preserve an existing `.git/` directory in the author-controlled checkout; this ZIP is a file snapshot and cannot restore historical commits or tags. The separate LaTeX delivery, approved PDFs and validation dossier are not part of this repository archive.

## 1. Establish the effective base and author decisions

Repository: `dsanmartins/acm_survey_repository`. An earlier read-only API observation (2026-12-06) recorded `main` at `6b6c5c26713991d965ff81fc72a07ef29a1b8a88`; see `docs/REMOTE_BASE_OBSERVATION_2026-12-06.json`. A subsequent read-only inspection on **2026-12-08** observed `main` at **599593b4c244e6a549d5d718c1f8a135719b9240**, with a root commit (no parents), no releases returned, and important root files absent. These remote observations must be reconfirmed and Git history continuity investigated before tagging. The attached ZIP does not contain `.git` and cannot restore a missing historical repository lineage.

In a new author-controlled clone, or a clean existing checkout after safeguarding unrelated work, re-read the remote default branch and latest commit immediately before incorporating changes. For example, the authors may run `git remote show origin`, `git ls-remote --symref origin HEAD`, `git fetch origin`, `git status --short` and `git log -1 origin/main`. If the base moved, review intervening changes; do not reset to the old observation, overwrite another author's work or force-push. Use the verified current default branch and the repository's review/merge workflow.

Before release, record author decisions for:

| Field / issue | Current preparation | Required manual completion |
|---|---|---|
| Repository version | **2.1.0, author-approved** | Keep this exact version in current metadata; no new scientific manuscript version |
| Planned Git tag | **v2.1.0, author-approved; not created** | Confirm availability locally/remotely and create only manually after the publication gate is closed |
| Exact source commit | Unassigned | Final reviewed/merged commit containing the public tree; do not assume the preparation SHA remains HEAD |
| Four CSV terms | **CONFIRMED (responsible-researcher declaration, 2026-12-07)** | Maintain the declaration and preserve all CSV data bytes; do not imply independent provider-contract verification |
| Zenodo ownership/routing | Not established by a GitHub read | Authorized account and exactly one archival route in the existing concept lineage |
| New version DOI / record ID | Unassigned | Obtain from Zenodo, never generate or recycle a historical identifier |
| Publication date | Unassigned | Record the actual date when publication occurs; do not invent it now |
| Title/authors/ORCIDs | Approved RC2 values | Preserve and compare all displayed fields; no new scientific/authorship decision inferred |

The final public version string must agree in `CITATION.cff`, `.zenodo.json`, README and CHANGELOG. The approved mapping is repository version `2.1.0` to planned GitHub tag `v2.1.0`. Do not replace it with a historical tag or another number without a new author decision. Journal DOI, volume, issue and acceptance metadata remain outside this repository preparation.

### Historical Git continuity safeguard

A ZIP with source files does not include the Git object database. The remote `main` inspected on 2026-12-08 appeared to be a new root commit, with no reachable parent and no GitHub releases returned; the earlier `v2.0.0` lineage therefore could not be confirmed from that remote snapshot. Before the new version is tagged, compare `git log --all --oneline --decorate`, `git reflog --all` and `git ls-remote --tags origin` in the author's original local clone and verify the original release archives. If the original history is present locally but not reachable remotely, agree on a non-destructive history recovery procedure with collaborators. Copying the ZIP files into a checkout does not restore commits, and `git push --force` must not be used as an automatic remedy.

## 2. Incorporate the public tree and inspect the diff

Create an author review branch from the effective current base. Copy **only** this component's contents, including reviewed dotfiles, into that checkout. Start with a dry-run comparison; for example, an author can use `rsync -a --dry-run --itemize-changes` from the extracted public folder to the checkout, with destination `.git/` protected. Do not use an indiscriminate deletion/mirroring command.

Review `git status --short`, `git diff --stat`, `git diff --name-status` and the full `git diff`. Confirm that `01_LATEX_SOURCE/`, `03_APPROVED_PDFS/`, private workspace folders, caches, source articles and local environments were not copied. New `current_rc2/` files are a named source/input namespace; they are not extra observations to add to root analytical totals.

The two XLSX companions are absent from this distribution. If a current remote checkout still tracks them, authors must review their previously approved exclusion, confirm that the complete CSV counterparts remain, and remove only those obsolete companions explicitly. Do not delete scientific CSVs, historical records, manifests or unrelated upstream files to make a tree comparison pass. Keep the immutable historical schedules under `history/`.

Inspect the current metadata and four author-confirmed CSV rights entries. `LICENSE` and legal notices remain unchanged; a new delivery inventory is not a rights grant. Selectively stage only reviewed paths when the authors are ready; review `git diff --cached` before committing. This document is not an instruction for an automated agent to stage anything.

## 3. Reproduce and preserve the approved source contract

Use an installed environment matching the supplied requirements, and a fresh output directory for each bounded check:

```sh
make verify
make verify-kappa
make reproduce
make composition
make verify-rc2 OUTPUT_DIR=../qcc-successor-science
make figures-rc2 OUTPUT_DIR=../qcc-successor-figures
make historical-rc2 OUTPUT_DIR=../qcc-successor-historical
make verify
```

Figure generation needs the scientific requirements and the separately documented PyMuPDF dependency/interpreter for the selection-vector derivative. Read the JSON results, not just the recording command's process exit: historical-action exit zero means failures were recorded, **not** that the nested historical tests passed.

Require the approved 243 bibliographic records, 1,554 consolidated items, 5,492 scopes, 3,700 memberships and 86 categories. Preserve the 243+7 bibliographic distinction, four approved P04 families, CASE-06 pending and all 58 undecided pairings. Retain known literal-title/label failures, private-authority/native-generator limits and exact-Python incompatibility separately; do not repair scientific inputs or old tests for a green badge.

In the separate delivery source component, `make all` must still yield **35/53 pages** and the approved PDF hashes, without modifying manuscript text or accepted provisional ACM metadata. That component stays out of the public repository upload.

## 4. Finalize metadata and the active inventory before sealing

The authors have approved `2.1.0` and planned tag `v2.1.0`; these values are consistently set in the active current metadata and release documentation. The bibliographic metadata-rights reservation is documented as closed by author declaration. No new number selection is needed. Leave historical files under `history/` untouched. Confirm the complete approved title and three creators/ORCIDs match the current manuscript. Keep component license exceptions and the four CSV reservations visible until their documentary basis is established.

For the preferred **manual Zenodo route**, first verify the authenticated account can create a new version in the existing concept lineage and that the same GitHub release will not also be archived automatically. If Zenodo provides an actual reserved DOI in the new-version draft, authors may record that genuine identifier before freezing the repository archive, clearly distinguishing reservation from publication. Do not type a guessed DOI, journal identifier or future publication date. Do not assume a local `.zenodo.json` file has configured an account, upload, ownership or integration.

After editing version/citation/checklist documentation, regenerate **only the current derived root** `MANIFEST_SHA256.csv`. The following author-run example follows the existing public inventory convention and leaves historical/scientific manifests untouched:

```python
from pathlib import Path
import csv, hashlib
root = Path('.')
manifest = root / 'MANIFEST_SHA256.csv'
files = []
for path in sorted(root.rglob('*')):
    if not path.is_file():
        continue
    rel = path.relative_to(root)
    if any(part in {'.git', '.cache', '__pycache__', '.venv'} for part in rel.parts):
        continue
    if str(rel).startswith('results/generated_figures/') or str(rel) == manifest.name:
        continue
    assert not path.is_symlink()
    files.append((str(rel), path.stat().st_size,
                  hashlib.sha256(path.read_bytes()).hexdigest()))
with manifest.open('w', newline='') as stream:
    writer = csv.writer(stream, lineterminator='\n')
    writer.writerow(['path', 'size_bytes', 'sha256'])
    writer.writerows(files)
```

Run `make verify` again after this refresh. Do **not** update `data/provenance/` reference seals, `current_rc2/` scientific manifests or any historical manifest merely to accommodate documentary edits. Refreshing the active distribution manifest is distinct from resealing science.

## 5. Authors create a commit, distinct tag and repository-only archive

Review staged content, test results and rights/version decisions. Authors then create the commit and push the review branch or complete their normal review/merge process. Record the **final merged source commit** after any squash/rebase; a reviewed branch SHA is not necessarily the final default-branch SHA.

Authors may create an annotated tag at that exact approved commit and push that distinct tag. Check for an existing name first and never move/reuse `v2.0.0`. The following remains an author-run template after the documentary checks and history review are complete: set `QCC_RELEASE_VERSION=2.1.0` and `QCC_RELEASE_TAG=v2.1.0`; set `QCC_RELEASE_COMMIT` to the actual final reviewed/merged commit, which is not assigned here.

```sh
git tag -a "$QCC_RELEASE_TAG" "$QCC_RELEASE_COMMIT" -m "$QCC_RELEASE_VERSION"
git push origin "$QCC_RELEASE_TAG"
git archive --format=zip --prefix=QCC_repository/ --output=../QCC_repository.zip "$QCC_RELEASE_TAG"
sha256sum ../QCC_repository.zip > ../QCC_repository.zip.sha256
```

The archive must contain the reviewed **public repository tree only**. Extract it freshly and run its public checks; compare every manifest file and the exact tag commit. Keep the commit/tag/ZIP SHA-256 association in the release record. Do not put a commit's own SHA inside that same commit as if it could certify itself. Do not upload the outer `QCC_RC2_PUBLICATION_READY.zip` as the dataset repository by mistake.

## 6. Authors publish the new GitHub release

Use GitHub's release interface, choose the newly approved tag and verify its exact commit. Start with a draft, attach the reviewed repository-only ZIP and its SHA-256 file, and inspect the title/version, notes, scope and known limitations before the authors publish. Do not edit or replace published v2.0.0 assets or its tag. Do not assume GitHub's autogenerated source archive is byte-identical to the explicit attached ZIP. See [GitHub's release instructions](https://docs.github.com/en/repositories/releasing-projects-on-github/managing-releases-in-a-repository), checked 2026-12-06.

## 7. Authors create a new Zenodo version in the existing lineage

Use the authenticated owner's existing record/version view, starting from the latest verified version in the lineage associated with version DOI **10.5281/zenodo.24349998** and concept DOI **10.5281/zenodo.24168010**. Confirm the account and actual current record before acting; GitHub administrator access does not establish Zenodo record ownership. The earlier DOI **10.5281/zenodo.24168011** remains historical.

Choose **New version**, not editing/overwriting the historical version's files and not an unrelated new deposit. Confirm that the new draft belongs to the same concept lineage. Upload the exact same explicit ZIP used for the GitHub release, complete the authorized version, creators, rights/component description and related GitHub tag/commit link, and review before publishing manually. If automatic GitHub archiving is enabled, choose and document one archival route before release so two competing deposits are not created. See [Zenodo's version-management instructions](https://help.zenodo.org/docs/deposit/manage-versions/), checked 2026-12-06.

## 8. Verify matching bytes and the assigned DOI, then update pointers

Download the explicit ZIP asset from both published records and compute SHA-256 locally for each. Require equality with each other and the sealed local repository-only ZIP. Test ZIP CRC, extract both, verify the complete active manifest and public numerical outputs, and compare the GitHub tag commit with the released source tree. A displayed checksum using another algorithm is not directly comparable to SHA-256.

Resolve the newly assigned **version DOI**, verify its record/files, creators, version and relation to the unchanged concept DOI. The concept DOI names the lineage; it is not the new version's exact-byte identifier. Update current citation/README/release descriptions with the real DOI and actual publication information only after verification.

If the DOI was not available before the immutable archive/tag was sealed, record it in a **separate documentary follow-up commit** and applicable metadata/description fields. Do not move the released tag or swap already archived files to hide that chronology. If metadata must appear inside the immutable archive, reserve the real DOI before sealing, or plan a separately authorized subsequent version. The approved RC2 manuscript and historical release records remain frozen; repository DOI follow-up is not permission to edit the article.

Record the final author/version decision, branch/commit/tag, actual DOI/record ID/date, archive name and hashes, sharing-terms disposition, reproduction evidence and any remaining limitations. Repository version 2.1.0 and planned tag v2.1.0 are author-approved. No actual commit/tag/release/deposit, new DOI or publication date is assigned or created by this preparation.
