---
name: credit-repair
description: >-
  Full end-to-end credit repair workflow for Tradeline Express. Use when a client needs a
  forensic credit report analysis, plan of action, dispute affidavits, bureau response
  handling, FDCPA letters, furnisher disputes, goodwill deletions, pay-for-delete
  negotiations, or secondary bureau freeze guidance. Covers FCRA, FDCPA, Metro 2, UCC, and
  CFPB frameworks. Features elite Anti-OCR affidavit generation with true dynamic
  variability, Chain of Custody challenges, MOV demands, and Conditional Acceptance &
  Estoppel (the poison pill provision). Always load this skill before beginning any credit
  repair task for Tradeline Express clients.
---

# Tradeline Express — Credit Repair Skill
**Brand:** Tradeline Express | **Specialist:** Chuma Black
**Parent Company:** Space Age AI Solutions
**Legal Framework:** FCRA, FDCPA, UCC, Metro 2, CFPB
**Target Timeline:** 10–30 days (fraud cases prioritized)

---

## WORKFLOW OVERVIEW

Execute phases in order. Do not skip phases.

| Phase | Task | Output |
|-------|------|--------|
| 1 | Forensic Credit Report Analysis | Forensic Analysis Document (PDF) |
| 2 | Plan of Action with Fee Breakdown | POA Document (PDF) |
| 3 | Secondary Bureau Freeze Checklist | Checklist delivered to client |
| 4 | Generate Dispute Affidavits | Notarized Affidavit PDFs per bureau |
| 5 | Generate Supplemental Letters | FDCPA / Furnisher / Goodwill / P4D Letters |
| 6 | Package and Deliver | Zipped client folder with instructions |
| 7 | Response Handling | Round 2+ escalation per bureau response |

---

## PHASE 1: FORENSIC CREDIT REPORT ANALYSIS

**Input required:** Client credit report (PDF) + personal info (name, address, SSN, DOB)
**Output template:** `templates/forensic_analysis_template.md`

### Negative Accounts
- Late payments, charge-offs, collections, bankruptcies, judgments, liens
- For each: creditor name, partial account number, balance, open/close date, status
- **Re-aging check:** Date of First Delinquency (DOFD) must be the original date — not
  reset when sold to a collector. Re-aged debts past 7 years from DOFD = FCRA violation.
- **Duplicate entry check:** Same account reported by original creditor AND collector
  simultaneously = double-reporting violation

### Hard Inquiries
- Authorized vs. unauthorized
- Any inquiry older than 2 years must be removed (FCRA limit)
- Verify permissible purpose under 15 U.S.C. § 1681b for each

### Personal Information Errors
- Old addresses, phone numbers, employer names, alternate name spellings
- Each unverified PII variation is a separately disputable item

### Metro 2 Compliance Violations
| Code | Violation | Significance |
|------|-----------|-------------|
| Code 26 | Balance > $0 on a charged-off account | Account should show $0 balance post charge-off |
| Code 05 | Account "transferred" but still showing balance | Transfer severs reporting obligation |
| Code 97 | Unpaid balance on a repossession | Deficiency balance rules vary by state |
| DA field | Missing or incorrect Date of First Delinquency | Drives the 7-year SOL clock — most exploited violation |
| Payment Rating | Inconsistency between payment history and current status | e.g., "never late" history with charge-off status |

### Statute of Limitations Analysis
- **Credit reporting SOL (FCRA):** 7 years from DOFD for most negatives; 10 years for Chapter 7
- **Legal collection SOL:** See `references/statute_of_limitations.md` — varies 3–10 years by state/debt type
- Flag expired-SOL accounts — collector has no standing to sue; use as leverage

### Score Impact Prioritization (Target in This Order)
1. Incorrect negative items — highest priority, easiest win
2. Collections under $1,000 — often uncollectable, collectors frequently don't respond to verification demands
3. Charge-offs with Metro 2 violations — strong legal basis forces bureau action
4. Unauthorized hard inquiries — quick removals with immediate score lift
5. Re-aged items — strong FCRA violation, high deletion rate
6. Late payments on open accounts — hardest to remove; pursue goodwill (Phase 5)

---

## PHASE 2: PLAN OF ACTION (POA)

**Output template:** `templates/plan_of_action_template.md`

### Fee Structure
| Service | Fee | Notes |
|---------|-----|-------|
| Forensic Analysis + POA | $99.00 | One-time, paid upfront |
| First Work Fee | $149.00 | Charged after Round 1 affidavits sent |
| Monthly Retainer | $99.00/month | Ongoing disputes, follow-ups, status updates |
| Per-Deletion Bonus (optional) | $50.00/item | Results-based add-on |
| Couples / Joint Plan | +$75.00/month | Added to monthly retainer |

### Multi-Round Strategy — Define All Rounds Upfront
- **Round 1:** Sniper approach — top 3–5 most legally vulnerable items. Never exceed 5
  to avoid "frivolous" designation under 15 U.S.C. § 1681i(a)(3). PII + inquiry sweep first.
- **Round 2:** Address bureau responses per `references/response_playbook.md`. Escalate
  "verified" items directly to furnisher with § 1681s-2(b) letter. Add next tier of items.
- **Round 3:** Unresolved items → CFPB complaint + State AG complaint. Final demand letter
  with explicit statutory damages notice under § 1681n ($100–$1,000 per willful violation).

---

## PHASE 3: SECONDARY BUREAU FREEZE

Load `references/secondary_bureaus.md` for all direct URLs.

Client action sequence:
1. Freeze Big Three (Equifax, Experian, TransUnion)
2. Freeze all secondary bureaus in reference file
3. Opt out of prescreened offers: https://www.optoutprescreen.com/
4. Create IRS IP PIN: https://www.irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin
5. Lock SSN: https://www.ssa.gov/myaccount/
6. Lock E-Verify: https://www.e-verify.gov/

---

## PHASE 4: GENERATE DISPUTE AFFIDAVITS

**Input schema:** See `templates/client_intake.json`

```bash
python3 scripts/generate_affidavits.py client_info.json disputes.json [category]
```

**Category options:** `pii` | `inquiry` | `account` | `full`

**Output:** One branded affidavit PDF per bureau, named:
`Affidavit_[Bureau]_[Category]_[ClientLastName]_[ClientFirstName].pdf`

### The Sniper Approach
- Target top 3–5 most legally vulnerable accounts per round
- Never exceed 5 — prevents "frivolous" dismissal under 15 U.S.C. § 1681i(a)(3)
- Run full PII + Inquiry sweep first to sever data links to negative tradelines

### True Anti-OCR Variability
The rebuilt `generate_affidavits.py` implements genuine variability:
- **10–12 phrase variations per section** (was 3)
- **Synonym substitution layer** — legal terms rotated through approved equivalents
- **Sentence structure randomization** — short/punchy vs. long/complex constructions
- **Paragraph reordering** — non-structural sections reordered between documents
- **Citation format rotation** — full USC citation vs. section-only vs. FCRA reference
- **Category-driven content** — PII sections only fire when category = `pii` or `full`;
  inquiry sections only fire when category = `inquiry` or `full`

### 10-Element Affidavit Structure
1. **Notarial Heading** — State, County, Date, Affiant full name, address, SSN last 4, DOB, Notice to Principal/Agent
2. **Declaration of Status** — Natural person protected under federal consumer law
3. **PII Discrepancy Challenge** *(pii/full only)* — Demand deletion of all unverified alternate names, addresses, phones, employers. Cite § 1681e(b).
4. **Hard Inquiry Challenge** *(inquiry/full only)* — Demand permissible purpose proof per § 1681b. Without original contract, inquiry is non-permissible and must be permanently deleted.
5. **Itemized Violations** — Targeted accounts (partially redacted: 1234****) with specific Metro 2/UCC/consumer law violation cited per item
6. **MOV Demand** — Invoke § 1681i(a)(7), demand full verification procedure including furnisher name, address, phone
7. **Chain of Custody Challenge** — Demand forensic proof tradelines were not compromised in CRA data breaches (Equifax, Experian, National Public Data). Without verified chain of custody, data fails § 1681e(b) maximum accuracy standard.
8. **Conditional Acceptance & Estoppel (The Poison Pill)** — 30 days to rebut with wet-ink contracts + Metro 2 Header Records. Failure = waiver of claim + § 1681n statutory damages trigger + permanent estoppel from reinserting disputed data.
9. **Regulatory Escalation Trigger** — Failure to permanently delete within 30 days = immediate CFPB + State AG complaints for deceptive trade practices.
10. **Signature + Jurat Block** — Affiant signature, date, full notary acknowledgment with seal space.

**NEVER USE IN ANY DOCUMENT:** "Poison Pill," "Self-Executing Contract," or "Silence is Admission"

---

## PHASE 5: SUPPLEMENTAL LETTERS

```bash
python3 scripts/generate_letters.py client_info.json disputes.json [letter_type]
```

| Type | Use Case | Legal Basis |
|------|----------|------------|
| `fdcpa_validation` | Collection account — demand collector prove debt validity | FDCPA § 1692g |
| `furnisher_dispute` | Direct dispute to original creditor, bypasses bureau | FCRA § 1681s-2(b) |
| `goodwill` | Paid account — request goodwill deletion | Relationship appeal |
| `pay_for_delete` | Active collection — payment in exchange for deletion | Negotiation |

**When to use each:**
- **FDCPA Validation** — Send within 30 days of first collector contact. Forces cease of all
  collection activity until debt is verified. If collector can't verify → must delete.
- **Furnisher Dispute** — When bureau returns "verified." Go directly to original creditor.
  § 1681s-2(b) creates an independent legal obligation to investigate. Second pressure point.
- **Goodwill** — Late payments on otherwise clean accounts the client has paid. No legal
  leverage; pure relationship appeal. Best on accounts 2+ years old with no recent lates.
- **Pay-for-Delete** — Legitimate debt within SOL. **Get written P4D agreement BEFORE any
  payment.** Once paid without agreement, all deletion leverage is permanently gone.

---

## PHASE 6: PACKAGE AND DELIVER

1. Compile all documents into folder: `[ClientLastName]_[ClientFirstName]_Round[N]`
2. Include `INSTRUCTIONS.md` with notarization steps and mailing addresses
3. Zip and deliver to client
4. Log round number, date sent, items disputed in case tracker

**Bureau Certified Mail Addresses:**
- **Equifax:** P.O. Box 740256, Atlanta, GA 30374
- **Experian:** P.O. Box 4500, Allen, TX 75013
- **TransUnion:** P.O. Box 2000, Chester, PA 19016

Send via **USPS Certified Mail, Return Receipt Requested** — creates the legal paper trail
required for § 1681n willful violation claims if bureau fails to respond.

---

## PHASE 7: RESPONSE HANDLING

Load `references/response_playbook.md` for complete decision trees. Log every response into
the round tracker schema in `references/scoring_and_tracking.md` — do not rely on folder names
and memory to reconstruct multi-round, multi-bureau status. When a CFPB complaint is warranted
(no response in 30 days, re-insertion, or unresolved Round 3 items), use the complaint
narrative shape and client status-update cadence in that same file.

| Bureau Response | Immediate Action |
|----------------|-----------------|
| "Deleted" | Log win, update score tracker, advance to next item |
| "Updated" | Verify update is accurate. If still negative → treat as "Verified" |
| "Verified" | Send furnisher dispute (Phase 5) + escalate to Round 2 |
| "Frivolous/Irrelevant" | Counter with unique legal basis + new evidence + prior dispute history |
| No response in 30 days | Bureau violated § 1681i(a)(1) — file CFPB complaint immediately |
| Re-insertion after deletion | Willful violation of § 1681i(a)(5)(B) — pursue § 1681n damages |

---

## REFERENCE FILES

| File | Load When |
|------|-----------|
| `references/secondary_bureaus.md` | Phase 3 — freeze checklist |
| `references/response_playbook.md` | Phase 7 — response handling |
| `references/statute_of_limitations.md` | Phase 1 — SOL analysis |
| `references/croa_compliance.md` | **Before Phase 2 (fees/contract) on any new client — blocking legal read** |
| `references/scoring_and_tracking.md` | Phase 4 (item scoring), Phase 6-7 (round tracker, CFPB complaints, client comms) |

## PHASE 0 (PREREQUISITE — BLOCKS PHASE 2): CROA COMPLIANCE CHECK

**Do not proceed to Phase 2 fee collection for a new client until `references/croa_compliance.md`
has been read and its disclosure/contract/billing-sequence requirements are satisfied.** The
fee structure in Phase 2 as originally written likely violates 15 U.S.C. § 1679b(b) (no
payment before services are fully performed) unless Texas's Credit Services Organization
framework has been confirmed by counsel to permit an advance fee. This is not optional
paperwork — CROA violations carry statutory damages and CFPB enforcement exposure for the
business itself, separate from anything done on behalf of a client.

## PHASE 1.5: DISPUTE ITEM SCORING (between Phase 1 and Phase 2)

Score every negative item found in Phase 1 against the 5-axis rubric in
`references/scoring_and_tracking.md` before drafting the POA. Sort descending; the score —
not gut feel — decides the Round 1 top-3-to-5. Makes item selection defensible and repeatable
across clients and specialists, and gives a documented answer if a bureau or attorney ever
asks why a specific item was prioritized.

## BRANDING
- **Business:** Tradeline Express | **Parent:** Space Age AI Solutions | **Specialist:** Chuma Black
- **Tradeline Logo:** `templates/tradeline_express_logo.png` — **NOT present in this package; drop the file in before first live run or PDF generation will fall back to text-only header.**
- **Space Age Logo:** `templates/space_age_logo.png`
- **Colors:** Navy `#0F172A` | Amber `#B45309` | White body text

---

## v2 CHANGELOG (this upgrade)
- Anti-OCR affidavit generator rebuilt: 10–12 phrase variations per section (was 3), synonym rotation layer, sentence-structure randomization, paragraph reordering, citation-format rotation.
- Added Chain of Custody challenge (CRA data-breach standing) and MOV demand as standalone affidavit elements (was folded into itemized violations).
- Added Metro 2 violation code table (26 / 05 / 97 / DA field / Payment Rating) to Phase 1 — highest-leverage addition, turns "dispute" into "cite a specific code violation."
- Formalized the 3-round dispute strategy with explicit § 1681i(a)(3) frivolous-dismissal ceiling (never exceed 5 items/round).
- Fixed missing `tradeline_express_logo.png` reference (flagged above — asset still needs to be supplied).

**Alternate fuller version:** `references/space-age-credit-repair-v2.0.md` — the 379-line "Space Age Credit Repair" v2.0 (2026-05-15) from PR #24. This SKILL.md (Tradeline Express) stays primary; pull extra letter templates/procedures from the reference when needed.
