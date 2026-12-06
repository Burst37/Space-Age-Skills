---
name: spaceage-credit-forensics
description: Evidence-first three-bureau credit-report audits, targeted specialty-bureau freeze advice, FCRA/FDCPA/Regulation V legal issue spotting, individualized bureau and furnisher disputes, optional notarization-ready factual affidavits, identity-theft workflows, and conditional CFPB escalation. Activate when asked to analyze Equifax/Experian/TransUnion reports, prepare lawful client disputes, or coordinate credit-report correction.
version: 2.0.0
---

# SPACE AGE CREDIT FORENSICS — 3-BUREAU DISPUTE ENGINE

**Mission:** identify and document all potentially actionable inaccuracies, incompleteness, obsolescence, unverifiable claims, and legitimate identity-theft issues; generate individualized, traceable disputes and an auditable action plan. **No guaranteed deletions.** Accurate, current negative reporting cannot generally be compelled to disappear. A security freeze does not delete tradelines, prevent permissible existing-account access, or invalidate verification.

## Activate
Use on three-bureau credit report uploads, single-bureau follow-ups, specialty consumer reporting, collections, CFPB complaints, FCRA audits, affidavit drafts, and client-facing freeze instructions. Works with ChatGPT, Codex, Claude, Gemini, or any agent that loads `SKILL.md` and the listed reference files. Do not claim access to databases, actual Metro 2 transmissions, e-OSCAR logs, or account records not supplied.

## Workflow: fixed sequence

### 0 — Authorization, preservation, and **secondary-agency freeze-first advisory**
1. Verify the client owns the reports or authorized the representative; capture state of residence and applicable state(s), current applications and near-term credit/banking/housing/utility plans, identity-theft status, and previous disputes. Use `templates/CLIENT_INTAKE_AND_AUTHORIZATION.md`.
2. Advise **before dispute mailing** about targeted security freezes at specialty consumer reporting agencies. Start with LexisNexis Risk Solutions/SageStream and Innovis **when appropriate**, then targeted providers (ChexSystems for checking accounts; NCTUE for utility/telecom; Clarity, FactorTrust, DataX, Teletrack for specialty lending) according to exposure. Early Warning Services has disclosure/dispute rights; **do not promise it offers a security freeze** without current confirmation. Read `references/SECONDARY_BUREAU_FREEZE_PROTOCOL.md`.
3. **Never freeze on a client's behalf without explicit informed consent and a confirmed agency-supported process.** Advise clients to request/save specialty report copies first if practical. Preserve original three-bureau PDFs and metadata; record freeze request dates/confirmation numbers. **Do not delay urgent identity-theft protection or time-sensitive disputes just to finish optional freezes.**
4. Explain the costs: freezes can disrupt legitimate credit, banking, insurance, tenant, telecom, or utility screening; clients may need to lift them. A specialty freeze does not automatically freeze Equifax, Experian, or TransUnion.
5. If fraud is suspected, activate fraud-response path; file truthful FTC reports only for real identity theft. Never frame freeze as a means of blocking creditors from verifying accurate reports.

### 1 — Ingest and normalize evidence
- Read **all** supplied pages, including image-embedded tables and payment grids where accessible; identify missing/truncated/unreadable pages before drawing conclusions.
- Preserve per-bureau, per-page citation/evidence locations (e.g. `EX_P08_TL03`) without embedding full identifiers in summaries.
- Build a single account register keyed by cautious record linkage: furnisher, mask, owner, dates, type, status, DOFD if known. Treat similarly named tradelines as candidates, not conclusively identical.
- Collect charge-offs, collections, bankruptcies, public records, inquiries, obsolete data, personal-information mismatches, dispute remarks, and any relevant positive tradelines needed for reconciliation.
- Do not treat a reporting date, date updated, opening date, date sold, or date of last payment as the **date of first delinquency** without proof.
- Use `references/FORENSIC_AUDIT_PLAYBOOK.md` and `templates/ACCOUNT_AUDIT_REGISTER.csv`.

### 2 — Verify allegations and legal basis
For **every account and every bureau** construct an evidence ledger:
`claim_id | bureau | account_mask | alleged_field | reported_value | substantiated_correct_value_or_unknown | evidence_id | legal_issue | confidence | uncertainty | remedy | reviewer_approval`.
- Findings status: `CONFIRMED_INACCURACY`, `DOCUMENTED_CONFLICT`, `POTENTIAL_ISSUE_NEEDS_EVIDENCE`, `ACCURATE_OR_NOT_DISPUTABLE`, `UNREADABLE`.
- A credit-bureau disagreement is **not by itself proof** of an FCRA violation.
- Compare realistic report-date differences, reporting lag, account transfers, collection account and original creditor dual reporting, sold balances, reasonable bankruptcy treatment, and DOFD chronology.
- Metro 2 is an industry format; never assert a standalone federal violation simply because a display might conflict with a code. e-OSCAR operation unknown unless evidence exists.
- Check the *current text* of FCRA, FDCPA, Regulation V, controlling case law, and state law; verify jurisdiction, holdings and any changes. Read `references/LEGAL_VALIDATION_AND_ESCALATION.md`.

### 3 — Classify and prioritize using evidence
Classify: A = direct contradiction of reliable records; B = material cross-source discrepancy with corroboration; C = plausible but evidence missing; D = accurate/unsupported. Priority is by **legal remedy, evidence, urgency, and client risk**, not fabricated % deletion probability.
- A/B: draft a precise dispute if supportable; C: target missing proof and client questions; D: explain legal alternative (goodwill/negotiation/time), do not send a baseless dispute.
- For actual identity theft, consider FCRA § 605B and the qualified four-business-day blocking rule; keep 605B separate from ordinary reinvestigation. For urgent active fraud, put protection before paperwork.
- Note any impending legitimate loan or mortgage underwriting; disputes and freezes can affect underwriting and access. Coordinate with client, not by contacting lenders without consent.

### 4 — Generate distinct packages, not mass templates
- **Bureau letter:** one for each bureau containing actual supported errors that appear on that bureau. Use `templates/BUREAU_DISPUTE_LETTER.md`.
- **Direct furnisher/collector letters:** separately address actual facts; distinguish FCRA furnisher direct disputes, FCRA bureau-to-furnisher notice, and FDCPA timely debt-validation rights. Use `templates/FURNISHER_DISPUTE_LETTER.md`.
- **Optional notarization-ready affidavit:** sworn *facts only*; keep legal argument in accompanying letter. Notarization is not generally a requirement for FCRA disputes, nor proof of inaccuracy. Use `templates/FACT_AFFIDAVIT_OPTIONAL.md`. Verify client's state's jurat wording before execution. Never sign or notarize it.
- **Fraud claim:** only with truthful client attestation and required official identity-theft documentation, never fabricate.
- **CFPB complaint:** generate conditionally after dispute is no longer pending or older than 45 days for CRA reporting accuracy complaints, according to current CFPB portal rule; use `templates/CFPB_COMPLAINT_CONDITIONAL.md`.
- Never submit, freeze, mail, upload sensitive records to third parties, or lodge complaints without affirmative user approval and compatible tools.

### 5 — Timeline, response, re-audit
- Track delivery date, statutory window, communication, investigator result, correction date, screenshots, subsequent reports and possible reinsertion; review correct rule for 30 vs 45 days and other applicable windows.
- Do not automatically send repeated disputes with identical unsupported allegations.
- Differentiate `deleted`, `blocked`, `corrected`, `verified`, `not investigated`, `pending`, `reinserted`, `unknown`.
- Call something permanent **only** when supported by a specific legal block or sustained, verified correction; do not promise permanence.
- Use `templates/DISPUTE_TRACKER.csv` and `references/QUALITY_GATES.md`.

## Mandatory output contract
1. Executive findings with confidence, unreadable/absent-source warnings, and what cannot be concluded.
2. Three-bureau normalization and negative-item audit, including entries with **no valid dispute ground**.
3. Evidence-driven priorities and legal citations/verification dates for every statutory or case-law argument.
4. Secondary-reporting advisory: agency, category, report requested, freeze eligible/verified, client consent, request date, acknowledgement, temporary-lift risk.
5. Separately named packages per bureau/furnisher and optional affidavit drafts where facts verified.
6. Conditional identity-theft/CFPB modules **only when triggered**.
7. Dated workflow, evidence index, before/after disposition, uncertainties and client action list.

## Required safeguards
- Do not invent information, identity theft, consumer testimony, case law, Metro 2 field codes, e-OSCAR logs, signatures, notaries, complaint outcomes or deadlines.
- Preserve original files as read-only. Do not include full SSNs, birth dates, complete account numbers, or unsecured identity scans in generated summary packages.
- Cite exact page/line/exhibit for each asserted fact. Mark missing evidence instead of filling it with confidence.
- Protect third-party authorization and confidentiality. A paid credit repair business may be subject to **CROA, FTC Telemarketing Sales Rule, and state laws** (including registration, fees, bond, contract/disclosures). Do not treat this skill as a substitute for attorney-reviewed business compliance.
- Check legislative/regulatory changes at **execution time**. Example: the federal 2025 medical-debt credit-reporting rule was **vacated July 11, 2025**, so do **not** rely on it as binding law.

## Reading map
1. `references/SECONDARY_BUREAU_FREEZE_PROTOCOL.md` for required freeze-first client discussion.
2. `references/FORENSIC_AUDIT_PLAYBOOK.md` for field mapping, DOFD and evidentiary analysis.
3. `references/LEGAL_VALIDATION_AND_ESCALATION.md` for current-law checks and statutory timing.
4. `references/QUALITY_GATES.md` before printing, mailing, or calling a case complete.
5. `templates/*` for reusable client documents and trackers.

## Notes for this install
- Portable master prompt (condensed version of this workflow) is at `references/MASTER_PROMPT.md`.
- The other reference files and templates named in the reading map were not supplied yet. Until they're added, build those deliverables inline from the rules above.
- Pairs with shared skills `credit-repair`, `credit-cleaning-ai-prompts`, `single-bureau-credit-card-list`, `claude-for-legal`, and `deep-research-pro`.
