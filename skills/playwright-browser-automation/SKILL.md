---
name: playwright-browser-automation
description: >-
  Full desktop browser automation via Playwright MCP or CLI. Enables Claude Code agents to
  control any browser programmatically for Higgsfield asset generation, LoyaltyBot V3
  upgrades, website QA, form automation, and multi-step workflows. TRIGGER: any mention of
  Playwright, browser automation, MCP browser, agent controls browser, web scraping,
  headless browser, automated form fill, Higgsfield pipeline, or batch asset download.
---

# PLAYWRIGHT BROWSER AUTOMATION
## Space Age AI Solutions — Agent Desktop Control Layer
**Source:** microsoft/playwright-mcp v0.0.70 + executeautomation/mcp-playwright
**Superpowers:** V5.0.7 | **Brand tokens:** Orbitron/DM Sans · #FF6B00 · OLED black · 8pt grid

---

## WHAT THIS SKILL ENABLES

Claude Code agents fully control a desktop browser — zero human input required mid-run:

| Capability | Space Age Application |
|---|---|
| Navigate / click / type / scroll / drag-drop | Higgsfield batch asset generation |
| Multi-step authenticated sessions | LoyaltyBot V3 loyalty signups |
| Screenshot + frame capture | Website QA before client delivery |
| File download + rename + organize | Asset automation output handler |
| Form fill + submit | Client onboarding, lead gen automation |
| DOM scraping + structured data extract | Brand extractor, competitor analysis |
| Batch job with session resume | All asset creation workflows |
| Device emulation (mobile / tablet / desktop) | Responsive QA for cinematic websites |
| Network request capture | API reverse engineering, debug |

---

## INSTALLATION

### Prerequisites
```bash
node -v    # Must be 18+. If missing: nodejs.org → install → verify
```

### Add MCP to Claude Code
```bash
# RECOMMENDED — Microsoft Official (most token-efficient, CLI-optimized for agents)
claude mcp add playwright @playwright/mcp@latest

# ALTERNATIVE — ExecuteAutomation (broader browser tool coverage, 143-device emulation)
npm install -g @executeautomation/playwright-mcp-server

# After install: restart terminal, then reload VS Code (Ctrl+Shift+P → Reload Window)
# Verify:
/mcp    # should list "playwright" under local MCPs
```

### Install Browsers
```bash
npx playwright install chromium    # sufficient for 95% of tasks (fastest)
npx playwright install             # all browsers (Chrome, Firefox, WebKit)
```

### Config Files

**mcp.json / claude_desktop_config.json:**
```json
{
  "mcpServers": {
    "playwright": {
      "command": "npx",
      "args": ["@playwright/mcp@latest"]
    }
  }
}
```

**VS Code one-liner:**
```bash
code --add-mcp '{"name":"playwright","command":"npx","args":["@playwright/mcp@latest"]}'
```

**Docker (headless server / CI):**
```bash
docker run -d -i --rm --init --pull=always \
  --entrypoint node --name playwright -p 8931:8931 \
  mcr.microsoft.com/playwright/mcp \
  cli.js --headless --browser chromium --no-sandbox --port 8931 --host 0.0.0.0
```

---

## CLI vs MCP — DECISION TABLE

| Mode | Token Cost | Best For |
|---|---|---|
| **CLI** (`playwright-cli`) | Low | High-throughput agents, batch jobs, large codebases |
| **MCP** | Higher | Persistent state workflows, self-healing, iterative DOM reasoning |

**Space Age default:** CLI for Higgsfield/asset pipelines · MCP for LoyaltyBot stateful automation

---

## FULL TOOL REFERENCE

### Navigation & Interaction
```
browser_navigate          → Go to URL
browser_click             → Click by selector or visible text
browser_type              → Type into input field
browser_scroll            → Scroll (direction + pixels)
browser_hover             → Hover over element
browser_drag              → Drag from → to
browser_drop              → Complete drag-drop onto target (v0.0.70+)
browser_key_press         → Keyboard shortcuts (Enter, Tab, Escape, Ctrl+A, etc.)
browser_select_option     → Dropdown selection
browser_check             → Check checkbox/radio
browser_uncheck           → Uncheck checkbox/radio
browser_upload_file       → Trigger file upload input
```

### Inspection & Data
```
browser_snapshot          → Full accessibility tree (structured, no vision needed)
browser_screenshot        → Visual PNG → base64 (requires --caps=vision for some flows)
browser_get_text          → Extract text from element
browser_evaluate          → Run arbitrary JavaScript in page context
browser_network_requests  → Capture calls (responseBody, responseHeaders — v0.0.70+)
browser_wait_for          → Wait for element / URL / condition / timeout
browser_title             → Current page title
browser_console           → Read browser console output
```

### Session & Context
```
browser_new_tab           → Open new tab
browser_close_tab         → Close tab
browser_switch_tab        → Switch active tab
browser_go_back           → Browser back
browser_go_forward        → Browser forward
browser_reload            → Hard reload
browser_set_viewport      → Resize viewport manually
browser_resize            → Device emulation (iPhone 15, iPad Pro, Desktop Chrome — 143 devices)
browser_save_session      → Persist auth/cookies to file
browser_load_session      → Restore saved session (bypass re-login)
browser_storage_state     → Export cookies + localStorage for isolated sessions
```

### Advanced / Dev
```
browser_pdf               → Print to PDF (--caps=pdf required)
browser_devtools          → DevTools access (--caps=devtools required)
browser_install           → Auto-install missing browser binaries
```

---

## ENVIRONMENT VARIABLES

```bash
PLAYWRIGHT_MCP_BROWSER=chromium              # chromium | chrome | firefox | webkit | msedge
PLAYWRIGHT_MCP_HEADLESS=false                # false = headed (debug) | true = headless (prod)
PLAYWRIGHT_MCP_CAPS=vision,pdf,devtools      # extra capabilities
PLAYWRIGHT_MCP_ALLOWED_ORIGINS=*             # trusted origins
PLAYWRIGHT_MCP_BLOCKED_ORIGINS=             # block list (evaluated before allow)
PLAYWRIGHT_MCP_SAVE_SESSION=true             # persist session to output dir
PLAYWRIGHT_MCP_SAVE_VIDEO=1920x1080          # record full session video
PLAYWRIGHT_MCP_SAVE_TRACE=true               # Playwright Trace for debugging
PLAYWRIGHT_MCP_STORAGE_STATE=./auth/session.json   # load cookies/localStorage
PLAYWRIGHT_MCP_TIMEOUT_NAVIGATION=60000     # nav timeout ms
PLAYWRIGHT_MCP_TIMEOUT_ACTION=5000          # action timeout ms
PLAYWRIGHT_MCP_ALLOW_UNRESTRICTED_FILE_ACCESS=true  # enable file:// URLs
PLAYWRIGHT_MCP_USER_AGENT=                  # custom UA string
PLAYWRIGHT_MCP_PROXY_SERVER=http://proxy:3128  # proxy support
PLAYWRIGHT_MCP_DEVICE="iPhone 15"            # device emulation preset
PLAYWRIGHT_MCP_SNAPSHOT_MODE=full            # full | none
PLAYWRIGHT_MCP_SECRETS_FILE=./.env.secrets   # dotenv secrets (passwords, tokens)
```

---

## SUPERPOWERS V5.0.7 INTEGRATION

### CLAUDE.md Block — Add to Every Project Using Playwright
```markdown
## Browser Automation (Playwright MCP)
MCP Server: @playwright/mcp@latest
Default browser: chromium
Mode: headless for batch | headed for debug
Session state: ./auth/{service}_session.json
Asset output: ./public/assets/
Batch resume: ./session-resume.md
QA output: ./qa/screenshots/

### Verification (/go)
After every automation run:
1. browser_screenshot final state → ./qa/run-complete-[timestamp].png
2. Verify all output files exist at expected paths
3. Update session-resume.md with status counts
4. Report: X completed / Y failed / Z skipped
```

### Permission Allowlist — `.claude/settings.json`
Eliminates all mid-run interrupts on standard browser tasks:
```json
{
  "allowedTools": [
    "mcp__playwright__browser_navigate",
    "mcp__playwright__browser_click",
    "mcp__playwright__browser_type",
    "mcp__playwright__browser_scroll",
    "mcp__playwright__browser_screenshot",
    "mcp__playwright__browser_snapshot",
    "mcp__playwright__browser_evaluate",
    "mcp__playwright__browser_wait_for",
    "mcp__playwright__browser_upload_file",
    "mcp__playwright__browser_save_session",
    "mcp__playwright__browser_load_session",
    "mcp__playwright__browser_network_requests",
    "mcp__playwright__browser_resize",
    "mcp__playwright__browser_new_tab",
    "mcp__playwright__browser_close_tab"
  ]
}
```

### Effort Levels
| Task | Level | Reason |
|---|---|---|
| Higgsfield batch (known workflow) | Low | Repetitive, scripted steps |
| LoyaltyBot site debugging | High | Unknown DOM, needs reasoning |
| Website QA automation | Medium | Standard pass/fail |
| Novel site first-time automation | High | Needs DOM adaptation |

### Focus Mode
For long batch runs: `/focus` → hides intermediate tool calls → shows only outcomes.
Toggle off when stepping through a failing sequence.

---

## SPACE AGE WORKFLOW TEMPLATES

### Template 1 — Higgsfield Asset Automation Pipeline
```markdown
## Batch Asset Generation
File: assets-to-generate.md

For each asset entry:
  1. Load cinematic-prompt-director skill
  2. Generate full prompt (150-200 words min, YAML output)
  3. browser_navigate → higgsfield.ai
  4. Select model:
     - Image: NanoBanana 2
     - Video (standard): Seedance 2.0 or Kling 3.0
     - Video (lipsync MV): Veo 3.1 only
     - Video (cost-save / silent): Hailuo 2
  5. Set aspect ratio + quality per asset spec
  6. browser_type prompt → Generate
  7. browser_wait_for completion → browser_click download
  8. Rename file: [project]-[section]-[descriptor].[ext]
  9. Move to output_path from spec
  10. Update session-resume.md: mark DONE

On failure:
  - Screenshot error state → ./qa/failures/
  - Mark FAILED in session-resume.md
  - Continue to next asset (never block batch on single failure)
```

### Template 2 — LoyaltyBot Site Debug
```markdown
## Debug Failing Site: [url]
1. browser_navigate [url] headed (PLAYWRIGHT_MCP_HEADLESS=false)
2. browser_snapshot → capture full DOM
3. Identify: form inputs, submit button, CAPTCHA type
4. Test manual click/type sequence step-by-step
5. Write updated FIELD_SELECTORS entry for loyaltybot
6. Test with 1 worker (--workers 1 --headless false)
7. Document fix in references/history.md
8. Never raise worker count above 2 on N6000 hardware
```

### Template 3 — Pre-Delivery Website QA
```markdown
## QA Checklist: [project-name]

Devices: Desktop 1440px | iPad Pro 11" landscape | iPhone 15

For each device:
  browser_resize to device → navigate → scroll full page
  Screenshot: hero / features / CTA / footer sections
  Test: all hover states / click targets / form submits
  Test: dark/light mode toggle
  Test: custom cursor on desktop
  browser_network_requests → verify zero 404s on assets
  browser_console → verify zero JS errors

Output: ./qa/[project]-qa-report.md + screenshots
Pass criteria: zero 404s, zero console errors, all interactions confirmed
```

### Template 4 — Session Resume State File
```markdown
# session-resume.md
Last updated: 2026-04-30T14:22:00Z
Total: 12 | Completed: 8 | Remaining: 3 | Failed: 1

| ID | Type | Status | Output Path | Notes |
|---|---|---|---|---|
| hero-vid-01 | video | DONE | /public/videos/project-hero-cinematic.mp4 | |
| product-img-01 | image | DONE | /public/images/product-hero-front.png | |
| product-img-02 | image | PENDING | /public/images/product-hero-angle.png | |
| feature-img-03 | image | FAILED | — | Timeout @ generation step |
```

---

## FILE NAMING — SPACE AGE STANDARD

| Type | Pattern | Example |
|---|---|---|
| Hero video | `[project]-hero-[descriptor].mp4` | `encore-hero-grace-ai-entrance.mp4` |
| Product image | `[project]-product-[view].png` | `xr-headset-product-front-studio.png` |
| 360 video | `[project]-360-[angle].mp4` | `xr-headset-360-orbit-blackbg.mp4` |
| Feature image | `[project]-feature-[section].png` | `encore-feature-scheduling-ui.png` |
| QA screenshot | `[project]-qa-[device]-[section].png` | `encore-qa-iphone15-hero.png` |

**NEVER:** `image_001.png` / `output.mp4` / `download.png` / `screenshot.png`

---

## DEBUGGING QUICK-REFERENCE

| Problem | Fix |
|---|---|
| MCP not in `/mcp` list | Restart terminal → Ctrl+Shift+P → Reload Window |
| `node: command not found` | Install Node 18+ from nodejs.org |
| Login wall blocks automation | Run `browser_save_session` once manually → reuse via `PLAYWRIGHT_MCP_STORAGE_STATE` |
| Element not found | `browser_snapshot` to get live DOM → adjust selector |
| Navigation timeout | Increase `PLAYWRIGHT_MCP_TIMEOUT_NAVIGATION` |
| CAPTCHA blocking | CapSolver (LoyaltyBot skill) or `--headed` for manual bypass |
| Permission prompts flooding | Run `/fewer-permission-prompts` after 1 day of use |
| Headed browser on headless server | Set `DISPLAY` env var + use `--port` HTTP transport mode |
| Batch stalling after failure | Check session-resume.md — skip FAILED entries, continue PENDING |

---

## NEVER DO

```
❌ Generic file names on downloads — always descriptive content-specific names
❌ Start batch without session-resume.md tracking active
❌ Skip browser_screenshot on QA tasks — visual proof is required for client delivery
❌ Exceed 2 workers on Intel Pentium Silver N6000
❌ Ignore CAPTCHA — always have CapSolver or manual bypass plan
❌ Resume a batch without reading session-resume.md first
❌ Use headed mode in production CI — headless only
❌ Store passwords in CLAUDE.md — use PLAYWRIGHT_MCP_SECRETS_FILE instead
```
