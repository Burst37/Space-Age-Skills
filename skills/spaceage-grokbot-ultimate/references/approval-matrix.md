# Approval Matrix

Use least-friction safe autonomy.

| Action | Default | Notes |
|---|---|---|
| Read/search public web | Auto | Cite/record sources for decisions |
| Read connected files | Auto | Stay within requested/necessary scope |
| Draft files/messages | Auto | Draft != send |
| Create local working files | Auto | Avoid secrets |
| Reversible repo edits | Auto when task clearly authorizes coding | Validate before completion |
| Create branch/commit | Ask if not clearly authorized | Never push by implication |
| Send email/DM/post | Approval | Unless user explicitly authorized exact send scope |
| Publish content/site | Approval | Preview first when practical |
| Production deploy | Approval | Unless explicit standing authorization exists |
| Purchase/paid upgrade | Approval | State amount/vendor |
| Delete data/account/project | Approval | Prefer archive/backup when possible |
| Permission/access changes | Approval | High impact |
| Credential entry | Secure handoff | Never write secrets into skill/log |
| Customer contact | Approval by default | Can be relaxed by explicit policy |
| Routine that performs external actions | Approval + clear boundary | Routine should fail closed |

## Fail-closed rules
- Missing/ambiguous target -> do not send/delete/publish.
- Stale or unavailable source -> report failure; do not substitute old data unless policy says so.
- Authentication failure -> request/recover auth; do not bypass controls.
- Unexpected cost -> stop before charge.
