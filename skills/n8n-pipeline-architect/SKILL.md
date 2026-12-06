---
name: n8n-pipeline-architect
description: >-
  Builds, documents, and debugs the full n8n automation topology for the Space Age local
  business lead gen pipeline. Knows every node, every API call, every conditional branch.
  Use when setting up the pipeline for the first time, adding a new automation step,
  debugging a failed node, or exporting the full workflow JSON for import into n8n.
  Trigger on: "build the n8n flow", "set up the automation", "wire up the pipeline", "the
  workflow broke", "add a step to the automation", or any n8n-related task.
---

# N8N PIPELINE ARCHITECT SKILL
## Space Age AI Solutions — Automation Topology

The full Space Age lead gen pipeline runs entirely in n8n. This skill knows every node, credential, and connection. It can output ready-to-import workflow JSON or debug any failed step.

---

## FULL PIPELINE TOPOLOGY

```
┌─────────────────────────────────────────────────────────────────┐
│  TRIGGER LAYER                                                   │
│                                                                  │
│  [Schedule: Every 6hrs] ──► [Google Sheets: Get New HIGH rows]  │
└────────────────────────────┬────────────────────────────────────┘
                             │ For each new HIGH row
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  PHASE 1 — BRIEF GENERATION                                      │
│                                                                  │
│  [Claude API: lead-to-brief]                                     │
│  Model: Haiku 4.5                                               │
│  Input: raw Sheets row                                           │
│  Output: build_brief YAML                                        │
│  Cost: ~$0.005                                                   │
└────────────────────────────┬────────────────────────────────────┘
                             │
                  ┌──────────┴──────────┐
                  │ Parallel branches   │
                  ▼                     ▼
┌──────────────────────┐   ┌──────────────────────────────────────┐
│  PHASE 2A            │   │  PHASE 2B                            │
│  SITE GENERATION     │   │  COPY GENERATION                     │
│                      │   │                                      │
│  [Claude API:        │   │  [Claude API:                        │
│   cinematic-         │   │   outreach-copywriter]               │
│   website-builder    │   │  Model: Haiku 4.5                    │
│   + local-seo]       │   │  Input: build_brief                  │
│  Model: Sonnet 4.6   │   │  Output: email_output + vapi_script  │
│  Input: build_brief  │   │  Cost: ~$0.004                       │
│  Output: HTML file   │   └──────────────┬───────────────────────┘
│  Cost: ~$0.13        │                  │
└──────────┬───────────┘                  │
           │                             │
           ▼                             │
┌──────────────────────┐                 │
│  PHASE 3             │                 │
│  DEPLOY TO VERCEL    │                 │
│                      │                 │
│  [Vercel API:        │                 │
│   Create Project]    │                 │
│  [Vercel API:        │                 │
│   Deploy File]       │                 │
│  Output: live URL    │                 │
│  Cost: $0            │                 │
└──────────┬───────────┘                 │
           │                             │
           └──────────┬──────────────────┘
                      │ Both branches complete
                      ▼
┌─────────────────────────────────────────────────────────────────┐
│  PHASE 4 — OUTREACH (Parallel)                                   │
│                                                                  │
│  ┌─────────────────────────┐   ┌─────────────────────────────┐  │
│  │  EMAIL SEND             │   │  VOICE AGENT                │  │
│  │                         │   │                             │  │
│  │  [Gmail API /           │   │  [Vapi: Create Assistant]   │  │
│  │   Instantly API]        │   │  [Vapi: Queue Call]         │  │
│  │  Personalized email     │   │  Scheduled: next business   │  │
│  │  with live preview URL  │   │  day 9am–11am local         │  │
│  │  Cost: ~$0              │   │  Cost: ~$0.30–$0.60/call    │  │
│  └─────────────┬───────────┘   └──────────────┬──────────────┘  │
│                │                              │                  │
└────────────────┼──────────────────────────────┼──────────────────┘
                 │                              │
                 ▼                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  PHASE 5 — CRM UPDATE                                            │
│                                                                  │
│  [Google Sheets: Update row]                                     │
│  Fields: status=contacted, site_url, email_sent_at,             │
│          vapi_call_id, vapi_scheduled_at                        │
└─────────────────────────────────────────────────────────────────┘
                              │
                 ┌────────────┴────────────┐
     (24–48hrs later)           (On Vapi webhook)
                 ▼                         ▼
┌────────────────────────┐  ┌──────────────────────────────────────┐
│  PHASE 6A              │  │  PHASE 6B — VAPI OUTCOME HANDLER     │
│  FOLLOW-UP EMAIL       │  │                                      │
│  (if no reply)         │  │  [Webhook: receive Vapi report]      │
│                        │  │  Route on outcome:                   │
│  [Gmail: send          │  │  booked → notify you via SMS         │
│   follow-up template]  │  │  interested → queue follow-up email  │
│                        │  │  declined → mark closed-lost         │
│                        │  │  no_answer → retry once, then email  │
└────────────────────────┘  └──────────────────────────────────────┘
```

---

## N8N CREDENTIALS REQUIRED

| Credential | Type | Notes |
|---|---|---|
| `ANTHROPIC_API_KEY` | HTTP Header | `x-api-key` header |
| `GOOGLE_SHEETS_OAUTH` | OAuth2 | Service account preferred |
| `GMAIL_OAUTH` | OAuth2 | Use a warmed sending domain |
| `VERCEL_TOKEN` | HTTP Header | `Authorization: Bearer` |
| `VAPI_API_KEY` | HTTP Header | `Authorization: Bearer` |
| `TWILIO_ACCOUNT_SID` | n8n Twilio node | For SMS fallback |
| `TWILIO_AUTH_TOKEN` | n8n Twilio node | For SMS fallback |

---

## KEY NODE CONFIGURATIONS

### Trigger — Schedule
```json
{
  "rule": { "interval": [{ "field": "hours", "hoursInterval": 6 }] }
}
```

### Google Sheets — Get New Rows
```json
{
  "operation": "readRows",
  "sheetName": "Leads",
  "filtersUI": {
    "conditions": [
      { "keyName": "priority", "condition": "equals", "keyValue": "HIGH" },
      { "keyName": "status", "condition": "equals", "keyValue": "" }
    ]
  },
  "limit": 10
}
```

### Claude API — Generic HTTP Node
```json
{
  "method": "POST",
  "url": "https://api.anthropic.com/v1/messages",
  "authentication": "genericCredentialType",
  "genericAuthType": "httpHeaderAuth",
  "sendHeaders": true,
  "headerParameters": {
    "parameters": [
      { "name": "anthropic-version", "value": "2023-06-01" },
      { "name": "content-type", "value": "application/json" }
    ]
  }
}
```

### Vercel Deploy — Create Project + Deploy
```javascript
// Step 1: Create project
POST https://api.vercel.com/v9/projects
{ "name": "{{$json.deploy.vercel_project_name}}", "framework": null }

// Step 2: Deploy
POST https://api.vercel.com/v13/deployments
{
  "name": "{{$json.deploy.vercel_project_name}}",
  "files": [{
    "file": "index.html",
    "data": "{{$json.site_html}}",
    "encoding": "utf-8"
  }],
  "target": "production",
  "projectSettings": { "framework": null }
}
```

---

## ERROR HANDLING

Every Claude API node must have an error branch:

```
[Claude API node]
      ├── Success → continue pipeline
      └── Error → [Sheets: Update row status="error"] 
                → [Slack/SMS: notify you]
                → Stop (don't send broken outreach)
```

**Common failures and fixes:**

| Error | Cause | Fix |
|---|---|---|
| `529 Overloaded` | Claude API rate limit | Add 30s wait node before retry |
| `invalid_api_key` | Wrong key format | Check header is `x-api-key` not `Authorization` |
| Vercel `409 Conflict` | Project name exists | Append `-2` suffix in name node |
| Vapi `422 Unprocessable` | Phone not E.164 format | Add phone formatter node before Vapi |
| Sheets empty results | No new HIGH rows | Expected — schedule runs every 6hrs |

---

## WORKFLOW EXPORT

When asked to output the full workflow, generate valid n8n JSON with:
- All nodes with correct `type`, `parameters`, `position`
- All connections as `{source_node}.main[0] → {target_node}.main[0]`
- All credentials referenced by name (not hardcoded keys)
- `staticData` empty
- `tags` including `["space-age", "lead-gen", "outreach"]`

---

## MONITORING

Add these nodes to track performance:

**Daily summary webhook** → Sheets formula or n8n Code node:
```javascript
// Count leads processed today
const today = new Date().toISOString().split('T')[0];
const todaysLeads = allRows.filter(r => r.created_at.startsWith(today));
return {
  processed: todaysLeads.length,
  sites_deployed: todaysLeads.filter(r => r.site_url).length,
  emails_sent: todaysLeads.filter(r => r.email_sent_at).length,
  calls_queued: todaysLeads.filter(r => r.vapi_call_id).length,
  estimated_cost: (todaysLeads.length * 0.14).toFixed(2)
};
```

---

## NEVER DO
- Never run more than 10 leads per batch — Claude API will rate limit
- Never deploy to Vercel without first validating the HTML isn't empty
- Never send email before the Vercel deploy confirms success (you need the live URL)
- Never queue a Vapi call without a valid E.164 phone number
- Never skip the CRM update step — you'll lose track of what was contacted

---

## SKILL CONNECTIONS
- **Upstream:** All skills feed into n8n nodes
- **Downstream:** Everything — this skill is the orchestration layer
- **Monitors:** lead-to-brief, cinematic-website-builder, outreach-copywriter, vapi-orchestrator
