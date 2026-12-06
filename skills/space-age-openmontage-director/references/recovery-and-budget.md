# Operation ledger and recovery

Use the companion ledger for paid operations; use canonical upstream cost artifacts for Backlot and pipeline governance. Reconcile both and avoid counting one charge twice in reports. Never pass raw API keys, tokens or signed URLs in fingerprints or CLI arguments. Fingerprint safe normalized generation inputs, source content hashes, adapter/model version and render settings, excluding secrets.

Commands (`--db` and `--budget` precede subcommand):
```
python scripts/job_ledger.py --db /project/space_age_jobs.sqlite --budget 5 reserve shot01 INPUT_SHA256 0.40
python scripts/job_ledger.py --db /project/space_age_jobs.sqlite --budget 5 intent shot01
python scripts/job_ledger.py --db /project/space_age_jobs.sqlite --budget 5 submitted shot01 PROVIDER_JOB_ID
python scripts/job_ledger.py --db /project/space_age_jobs.sqlite --budget 5 finish shot01 completed 0.40 --evidence "provider invoice/status reference"
python scripts/job_ledger.py --db /project/space_age_jobs.sqlite --budget 5 snapshot
```
`reserve` is repeat-safe only when operation ID, fingerprint and estimate are identical. A changed retry uses a new attempt ID. `intent` precedes the actual provider call. `submitted` records the remote ID. Never call a provider automatically from this helper. A timeout after `intent` has an ambiguous submission result; use `unknown` and look up remote status before another submission. It keeps the estimate reserved.

State flow: reserved → submitting → submitted → completed/failed; submitting/submitted → unknown → submitted or terminal after provider reconciliation. Cancel only a never-submitted reserved operation. Finish requires a nonempty billing evidence note and known actual billed cost (including zero only when verified). The helper enforces evidence presence, not authenticity; retain an actual provider status/invoice record. A completion with actual cost over budget is recorded honestly and blocks future reservations. Snapshot shows the overrun; it cannot undo a provider charge.

Event history retains each operation state, remote ID, estimate, actual charge and billing note as a transaction-local snapshot. SQLite BEGIN IMMEDIATE serializes local updates; WAL and FULL synchronous mode protect transactions. Use one local database, not network filesystems or separate per-agent ledgers. This is not a multi-host billing service. Reconcile upstream tracker values before advancing. Budget at database creation is immutable via this CLI; revise budget only with documented authorized migration, not by re-opening with a larger --budget.

Failure classification:
- Auth/access: verify configuration without echoing secrets; stop repeated paid attempts.
- Rate limit: follow Retry-After and bounded retries within authorization.
- Unknown submission/network timeout: recover by remote ID or provider request history; retain reservation.
- Quality failure: preserve source, change one prompt/control dimension, charge retry explicitly.
- Corrupt download/render: retry retrieval/local render from known completed remote job; do not generate anew.
- Changed source/creative decision: compare fingerprint, append decision revision, invalidate only dependent outputs.
