---
name: claude-project-setup
description: Use this when setting up or auditing a Claude Project (claude.ai/projects) for a workstream, client, or brand so Claude stops needing a re-brief every chat.
---
# Claude Project setup
Goal: one workspace per workstream that keeps context, so no chat starts from zero.

## What a Project is
- Custom Instructions: persistent system prompt. Holds BEHAVIOR.
- Knowledge base: files read in every chat. Holds FACTS.
- Chats share instructions and files but NOT each other's history. Cross-chat info must live in the knowledge base.
- Paid plans auto-switch to RAG near the context limit (about 10x capacity).

## Steps
1. Scope: one project per workstream (Content Marketing, Client X Website), never one "Work" bucket. Description is for you only; Claude can't see it.
2. Instructions cover: who you are; main tasks; tone/style; default output format; assumed domain knowledge; what Claude must never do. Add "Don't ask clarifying questions unless genuinely blocked."
3. Knowledge base: PDF/DOCX/TXT/CSV/HTML, up to 30MB each, no count limit. Focused 1-3 page docs beat one giant file. Descriptive names ("Brand Voice Guide v3"). Never dump old chats in.
4. Sort: behavior (role, tone, format, limits) goes in instructions; changing facts (prices, brand guide, SOPs, past work) go in files, edited when facts change.
5. Test retrieval: "Based on the [file] in this project, how should I ...?" and check it uses the right doc.
6. Run 3 real test chats, then adjust.

## Maintenance
- Monthly: remove stale and duplicate files. A stale knowledge base is worse than none.
- Long deliverables: new chat per section inside the project; long threads degrade.

## Avoid
- One project for everything. One-line instructions. Upload once, never update.

## Sharing/limits
- Team/Enterprise: share with "Can use" or "Can edit"; chats stay private unless shared.
- Free: 5 projects. Paid: unlimited.

Source: ZYNQ (@0xzynq) X article "How to Actually Set Up Claude Projects", 2026-07-12.
