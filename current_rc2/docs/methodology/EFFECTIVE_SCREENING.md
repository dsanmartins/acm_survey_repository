# Effective full-text screening after the LC0297 resolution

Recorded resolution: 2026-11-05T16:37:25+00:00; authority: RESEARCHER_AUTHORIZED.

| Layer | Source | INCLUDE | EXCLUDE | UNCERTAIN | No eligibility decision |
| --- | --- | ---: | ---: | ---: | ---: |
| Original historical screening | `records/fulltext.csv`, frozen QCC-FT-1.1 / BATCH_04_FINAL | 243 | 9 | 1 | 3 |
| Effective screening | `../../results/effective_screening/fulltext_effective_256.csv` | 243 | 10 | 0 | 3 |

The effective main-assessment subset has 234 INCLUDE, 7 EXCLUDE, 0 UNCERTAIN (241 records). Pilot decisions remain 9 INCLUDE and 3 EXCLUDE. Both complete populations retain 256 records. Selected IDs remain exactly the same 243; the analytical inventory remains 242 and the item-bearing cohort 240. LC0297 is absent from extraction and accepted RQ1–RQ5 data. All 58 pairing proposals remain undecided.

- [Subsequent addendum](addenda/QCC-FT-1.1-ADD-01/addendum.md).
- [Researcher-authorized resolution event](addenda/QCC-FT-1.1-ADD-01/LC0297_resolution.json).
- [Exact existing historical evidence](addenda/QCC-FT-1.1-ADD-01/historical_evidence.json).
- [Other FT-I2=NO cases and unchanged E1–E7 precedence](addenda/QCC-FT-1.1-ADD-01/FT_I2_NO_precedence_review.json).
- [New authority hashes](addenda/QCC-FT-1.1-ADD-01/authority_manifest.json).
- [Historical protocol](originals/QCC-FT-1.1.md) and [historical selection accounting](STUDY_SELECTION.md), both unchanged under their original seal.

Reproduce only the new derived layer with `python -m qcc.effective_screening --generate` or `make effective-screening`. Check it read-only with `python -m qcc.effective_screening --check`; `make validate` checks both layers. `make reproduce` regenerates the effective layer before normal reproduction. The validator rejects any change outside LC0297, unsupported events, historical drift, changed selected IDs, or LC0297 entering accepted data. E8 is recognized only by the new validator; the historical validator still checks its original 243/9/1 state.

The effective CSV retains every historical field, including the historical protocol and screening date. Only the LC0297 decision and primary exclusion fields differ; appended metadata identifies the historical decision, resolution ID, addendum, researcher authority, and actual recording timestamp. No original file, protocol version, decision record, or historical hash was overwritten. No new source assessment or additional reviewer is asserted. The event and projection are public-repository inputs; normal generation requires no private source or network.
