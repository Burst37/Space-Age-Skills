---
name: sa-autonomous-loops
description: Space Age skill: sa-autonomous-loops (orchestrator)
---

# SPACE AGE — Autonomous Pipeline Loops

Bash scripts and architectures for running the pipeline without babysitting.

## Loop Spectrum
| Pattern | Daily Volume |
|---------|-------------|
| Sequential Batch | 5-25 sites |
| Infinite Agentic Loop | 25-80 sites |
| Hermes 24/7 (VPS systemd) | 80+ sites |
| Quality Gate Loop | Retry failures |

## 1. Sequential Batch (sa-pipeline-batch.sh)
```bash
#!/bin/bash
set -e
BATCH_SIZE=${1:-10}
STOP_FILE=".stop-pipeline"
COST_LOG="./logs/cost-$(date +%Y%m%d).log"

tail -n +2 leads.csv | head -n "$BATCH_SIZE" | while IFS=',' read -r name address phone website score; do
  [ -f "$STOP_FILE" ] && { echo "STOP FILE — shutting down"; break; }
  SITE_ID=$(echo "$name" | tr ' ' '_' | tr '[:upper:]' '[:lower:]')
  
  # Brief → Build → SEO → Quality Gate → Outreach → Deploy
  claude -p "$(cat prompts/lead-to-brief.txt) INPUT: name='$name', score='$score'" \
    --output-format json > "./sites/$SITE_ID-brief.json"
  node scripts/build-site.js --brief "./sites/$SITE_ID-brief.json" --model deepseek-v4-pro
  node scripts/inject-seo.js --html "./sites/$SITE_ID.html"
  
  SCORE=$(node scripts/quality-check.js --html "./sites/$SITE_ID.html")
  [ "$SCORE" -lt 4 ] && node scripts/build-site.js --model minimax --enhanced
  
  DEPLOY_URL=$(node scripts/vercel-deploy.js --name "$SITE_ID")
  echo "[DEPLOYED] $name → $DEPLOY_URL" | tee -a "$COST_LOG"
  sleep 3
done
```

## 2. Infinite Agentic Loop (sa-infinite-loop.sh)
```bash
#!/bin/bash
MAX_ITERATIONS=${1:-999999}
PARALLEL_WORKERS=5
STOP_FILE=".stop-pipeline"
COMPLETED="./logs/completed-sites.txt"
FAILED="./logs/failed-sites.txt"

ITERATION=0
while [ $ITERATION -lt $MAX_ITERATIONS ]; do
  [ -f "$STOP_FILE" ] && { echo "Kill switch triggered"; break; }
  ITERATION=$((ITERATION + 1))
  
  BATCH=$(node scripts/get-next-batch.js --size $PARALLEL_WORKERS \
    --completed "$COMPLETED" --failed "$FAILED")
  [ -z "$BATCH" ] && { echo "CSV exhausted"; break; }
  
  echo "$BATCH" | parallel --jobs $PARALLEL_WORKERS \
    node scripts/process-single-site.js --site-id {} \
    --log-success "$COMPLETED" --log-failure "$FAILED"
  
  node scripts/update-cost-tracker.js
  
  [ $((ITERATION % 10)) -eq 0 ] && \
    node scripts/telegram-notify.js --message "Iteration $ITERATION: $(wc -l < "$COMPLETED") built"
done
```

## 3. Hermes 24/7 Systemd Service
```ini
[Unit]
Description=Space Age Hermes Pipeline Agent
After=network.target

[Service]
Type=simple
User=root
WorkingDirectory=/root/space-age-pipeline
ExecStart=/usr/bin/node /root/space-age-pipeline/hermes-agent.js
Restart=always
RestartSec=10
EnvironmentFile=/root/.env

[Install]
WantedBy=multi-user.target
```

## 4. Quality Gate Retry Loop
```bash
#!/bin/bash
for site_brief in $(grep -l "score:[0-3]" ./sites/*.json 2>/dev/null); do
  SITE_ID=$(basename "$site_brief" -brief.json)
  node scripts/build-site.js --brief "$site_brief" \
    --output "./sites/$SITE_ID.html" --model minimax --enhanced --attempt 2
  NEW_SCORE=$(node scripts/quality-check.js --html "./sites/$SITE_ID.html")
  echo "$SITE_ID: new score = $NEW_SCORE"
done
```

## 5. De-Sloppify Pass (Run After Every Batch)
```bash
claude -p "Review all HTML files in ./sites/ from the last batch.
1. Remove placeholder text (Lorem ipsum, TODO, [INSERT NAME])
2. Verify business name matches brief exactly
3. Remove test phone numbers (555-xxx-xxxx)
4. Verify Space Age 'Built by' badge in footer
5. Check GSAP CDN link is unpkg.com (not jsDelivr)
DO NOT change design, layout, or animation. Report files modified."
```

## Live Monitoring
```bash
watch -n 5 'echo "PIPELINE STATUS" && \
  echo "Completed: $(wc -l < logs/completed-sites.txt)" && \
  echo "Failed: $(wc -l < logs/failed-sites.txt)" && \
  echo "Cost: $(node scripts/cost-summary.js)" && \
  echo "Workers: $(ps aux | grep pipeline | grep -v grep | wc -l)"'
```

## NEVER DO
- Run without .stop-pipeline kill switch
- Skip Quality Gate (score <4 → retry, not deploy)
- Run without cost logging per iteration
- Deploy without De-Sloppify pass
