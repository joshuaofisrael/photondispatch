# Legal hold archive (reversible)

Copied article JSON for features withheld under the 2027-01 legal gate.
Original pages stay at their URLs as hold notices (HTTP 200), not 404s.
Do not delete these files. To restore, remove `status: HOLD_REVIEW` / related
`review_flags` only after Joshua/counsel clearance, then rebuild.

| Slug | Hold reason | Flag |
|---|---|---|
| `ibm-quantum-job-sharing-patent` | Patent facts taken from The Quantum Insider citing Patentlyze; no USPTO/PatentsView primary link or commercial-use proof for aggregator-derived patent detail | `LEGAL_HOLD_PATENT_DATASETS=true` |
| `fca-quantum-experimentation-group-financial-crime` | Pre-existing HIGH hold (financial-crime wording) plus stale “closes 31 December 2026” registration line after that date | `LEGAL_HOLD_FCA_ARTICLE=true` |

Feature flags are also recorded in `legal_hold_flags.json` and read by `build.py`.
