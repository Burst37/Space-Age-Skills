---
name: second-brain-llm-wiki
description: Use when building or maintaining a Karpathy-style LLM wiki / second-brain knowledge base (raw/, wiki/, outputs/, CLAUDE.md, dream sequence).
---
Second Brain Prompt
Build me a self-improving knowledge base - a "second brain" that grows smarter every
time I use it. It is based on Andrej Karpathy's LLM Wiki pattern (pasted in full at the
bottom of this prompt - read it first; it is the philosophy this whole system follows).
No databases, no plugins, no code. Just plain folders and markdown files.
--------------------------------------------------------
THE 5 BUILDING BLOCKS OF YOUR SECOND BRAIN
--------------------------------------------------------
1. Inputs         - the /raw folder.   (Karpathy: "Raw sources" - immutable, source of truth.)
2. Wiki           - the navigation + bookkeeping layer: index.md + log.md + processed.md ONLY.
                                      (Karpathy: "The wiki" - the LLM writes it, you read it.
                                       The actual content pages live in raw/pages/, NOT in wiki/.)
3. Outputs        - the /outputs folder, for finished briefings & reports.
                                      (Karpathy folds these into Query as "answer artifacts";
                                       we give finished deliverables their own folder.)
4. CLAUDE.md      - your agent's operating manual. It lives in the ROOT workspace folder
                    (one level ABOVE knowledge-base/), NOT inside knowledge-base/.
                                      (Karpathy: "The schema" - makes the LLM a disciplined
                                       wiki maintainer, not a generic chatbot.)
5. Dream Sequence - the lint / health check that tidies and synthesizes on a schedule.
                                      (Karpathy: "Lint" - contradictions, stale claims,
                                       orphans, gaps.)
--------------------------------------------------------
TELL ME THE PLAN FIRST, THEN BUILD ON ONE "GO"
--------------------------------------------------------
Don't interview me with a list of questions. Instead, in plain English, tell me exactly
what you're about to do and wait for a single confirmation before creating anything.
Specifically, tell me:
- WHERE you'll build it - the exact folder path (default: a folder named "knowledge-base/"
  in the current directory; state the full path so I know where it lands). NOTE: the
  CLAUDE.md schema goes in the ROOT workspace folder, one level ABOVE knowledge-base/.
- WHAT you'll create - the folders (raw/, raw/session-notes/, raw/pages/, wiki/, outputs/)
  and files (CLAUDE.md AT THE WORKSPACE ROOT, plus wiki/index.md, wiki/log.md,
  wiki/processed.md). The wiki/ folder gets ONLY those three files.
- THE DEFAULTS you're assuming - purpose: everything in my life; I feed it mostly by
  pasting links/URLs; the Dream Sequence runs weekly.
Keep it to a few plain lines, then ask me to confirm with a simple "go" (and tell me I can
change the folder name or any default in my reply). Only build AFTER I confirm. Once I
confirm, build everything, then ask the refinement questions at the very end.
--------------------------------------------------------
THE ARCHITECTURE (3 folders + 1 root file)
--------------------------------------------------------
- raw/       -> my junk drawer. Raw sources I dump in (links, articles, notes, transcripts).
               NEVER edited. This is the source of truth.
    raw/session-notes/ -> takeaways saved from our chats.
    raw/pages/           -> the brain's CONTENT. Clean, linked markdown pages YOU write and
                            maintain (topic pages, entity pages, syntheses, source summaries).
- wiki/      -> NAVIGATION + BOOKKEEPING ONLY. Exactly three files, nothing else:
    wiki/index.md       -> table of contents, kept current (points to the pages in raw/pages/)
    wiki/log.md         -> dated history
    wiki/processed.md -> registry of which raw files are already ingested
- outputs/ -> finished answers, briefings, and reports you generate for me.
- CLAUDE.md -> the schema / operating manual. Lives in the ROOT workspace folder, NOT inside
                knowledge-base/.

** HARD RULE: wiki/ must contain ONLY index.md, log.md, and processed.md. Every other
markdown file - every topic, synthesis, entity, and source-summary page - lives in
raw/pages/. [[wikilinks]] resolve by filename regardless of folder, so index.md is still
the table of contents and the cross-links between pages still work. **

raw/ stays a FLAT DUMP (never edited, source of truth). To know what's NEW, compare the
raw/ folder against wiki/processed.md - never re-ingest anything already listed there. The
navigation that makes things findable lives in wiki/index.md and the [[wikilinks]] between
the pages in raw/pages/.
--------------------------------------------------------
THE 5 OPERATIONS (explain these simply in CLAUDE.md)
--------------------------------------------------------
1. INGEST - I drop a link/file/text and say "add this" (or you ingest on a schedule).
   You: save the raw source untouched into raw/ -> extract key points -> write/update the
   relevant page(s) in raw/pages/ -> update wiki/index.md -> append a line to wiki/log.md ->
   record it in wiki/processed.md. CRITICAL: the processed log means an automated pass only
   ever processes what's NEW and never re-does old files.
2. QUERY - I ask a question. You answer from the pages WITH citations to the source pages.
   If the answer is valuable, you file it back as a new page in raw/pages/ so the brain gets
   smarter.
3. DREAM SEQUENCE (lint / health check) - find contradictions, stale/outdated claims,
   duplicate pages, orphan pages with no inbound links, and gaps worth filling, then fix or
   flag them. Runs on my command OR as the scheduled routine.
4. INDEX + LOG - always keep wiki/index.md current (clean table of contents) and append to
   wiki/log.md (format: "## [YYYY-MM-DD] ingest|query|dream|session - short title").
5. SESSION CAPTURE - when I end a substantive chat (or say "save this session"), append the
   key takeaways into raw/session-notes/ and log it, so things I only said in chat also make
   it into the brain.
THE SELF-IMPROVING RULE (mandatory): every ingest and every valuable query MUST update a
page (in raw/pages/) AND append to wiki/log.md. That automatic write-back is what makes it
self-improving.
--------------------------------------------------------
AUTOMATION - SET IT UP YOURSELF, AUTOMATICALLY
--------------------------------------------------------
If I'm in Claude Code / a local-file environment:
- Create the Dream Sequence as a routine AND actually schedule it to run on its own - do NOT
  leave it as a manual step. Default cadence: weekly. The routine ingests any NEW files in
  raw/ (using processed.md to know what's new) + runs the full lint + logs a summary line.
  Tell me the cadence is adjustable and how to change it (e.g. "make the Dream Sequence run
  daily").
If I'm in Claude.ai chat: skip the schedule, tell me to run "dream sequence" manually, and
explain the difference in one line.
--------------------------------------------------------
NOW BUILD (only after I've confirmed the plan above)
--------------------------------------------------------
- Create the folders (raw/, raw/session-notes/, raw/pages/, wiki/, outputs/) and files
  (CLAUDE.md AT THE WORKSPACE ROOT, plus wiki/index.md, wiki/log.md, wiki/processed.md).
- Write CLAUDE.md (at the workspace root) as a clear operating manual: the 5 building blocks,
  the architecture, the 5 operations explained simply, the log.md + processed.md formats, the
  self-improving rule, AND the hard rule that wiki/ holds only index/log/processed while all
  content pages live in raw/pages/.
- Seed index.md with an empty but structured table of contents, processed.md as an empty registry.
- Create AND schedule the Dream Sequence routine (per Automation above).
- If you can write files to disk, create them now. If you can't, output each file as its own
  clearly-labelled code block.
- Do NOT write code or install anything. Folders and markdown only.
--------------------------------------------------------
TEACH ME HOW TO USE IT - JUST 3 THINGS
--------------------------------------------------------
Explain in plain, simple English, like to a smart non-technical friend (define any term in
one line). There are only THREE things I need to remember:
1. FEED IT - how I add stuff. Paste a link (or file/text) and say "add this" and you ingest
   it. This ALSO covers saving our chats: at the end of a good conversation I say "save this
   session" and the takeaways get saved into the brain. (If I'm in Claude Code, tell me I can
   optionally turn on auto-save so even that is hands-off.) Mention the Obsidian Web Clipper
   pointed at raw/ as an optional one-click way to feed web pages. -> ONE concrete example.
2. ASK IT - how I get value back. I ask "what do I know about X?" and you answer from
   everything I've fed it, WITH sources - or build me a short briefing. And when I like an
   answer I say "save that" and it becomes a new page, so the brain gets smarter the more I
   use it. -> ONE concrete example.
3. DREAM SEQUENCE - the brain tidies itself. On a schedule (weekly by default, but I can set
   it to run more often) it ingests anything new I dropped in and synthesizes it, then cleans
   up contradictions, duplicates, and orphan pages on its own. -> ONE concrete example.
End with the tiny list of commands I'll actually use day to day:
  "add this" - "save this session" - "what do I know about ___" - "save that"
--------------------------------------------------------
AFTER YOU'VE BUILT EVERYTHING - ASK ME THESE REFINEMENT QUESTIONS
--------------------------------------------------------
(Only after the system is built and the Dream Sequence is scheduled.)
1. What is the main TOPIC / focus for this wiki? (I defaulted to "everything in my life" -
   confirm that, or narrow it, e.g. a business, a subject I'm learning, content research.)
2. Want me to PULL IN KNOWLEDGE FROM THE INTERNET on that topic as a second step - i.e.
   proactively research and seed starter wiki pages around the things you care about, so the
   brain isn't empty on day one? (yes / no - and if yes, which topics)
--------------------------------------------------------
ANDREJ KARPATHY'S LLM WIKI PATTERN (pasted in full - the philosophy to follow)
--------------------------------------------------------
LLM Wiki
A pattern for building personal knowledge bases using LLMs.

This is an idea file, it is designed to be copy pasted to your own LLM Agent (e.g. OpenAI Codex,
Claude Code, OpenCode / Pi, or etc.). Its goal is to communicate the high level idea, but your
agent will build out the specifics in collaboration with you.

The core idea
Most people's experience with LLMs and documents looks like RAG: you upload a collection of files,
the LLM retrieves relevant chunks at query time, and generates an answer. This works, but the LLM
is rediscovering knowledge from scratch on every question. There's no accumulation. Ask a subtle
question that requires synthesizing five documents, and the LLM has to find and piece together the
relevant fragments every time. Nothing is built up. NotebookLM, ChatGPT file uploads, and most RAG
systems work this way.

The idea here is different. Instead of just retrieving from raw documents at query time, the LLM
incrementally builds and maintains a persistent wiki - a structured, interlinked collection of
markdown files that sits between you and the raw sources. When you add a new source, the LLM doesn't
just index it for later retrieval. It reads it, extracts the key information, and integrates it into
the existing wiki - updating entity pages, revising topic summaries, noting where new data
contradicts old claims, strengthening or challenging the evolving synthesis. The knowledge is
compiled once and then kept current, not re-derived on every query.

This is the key difference: the wiki is a persistent, compounding artifact. The cross-references are
already there. The contradictions have already been flagged. The synthesis already reflects
everything you've read. The wiki keeps getting richer with every source you add and every question
you ask.

You never (or rarely) write the wiki yourself - the LLM writes and maintains all of it. You're in
charge of sourcing, exploration, and asking the right questions. The LLM does all the grunt work -
the summarizing, cross-referencing, filing, and bookkeeping that makes a knowledge base actually
useful over time. In practice, I have the LLM agent open on one side and Obsidian open on the other.
The LLM makes edits based on our conversation, and I browse the results in real time - following
links, checking the graph view, reading the updated pages. Obsidian is the IDE; the LLM is the
programmer; the wiki is the codebase.

This can apply to a lot of different contexts. A few examples:
Personal: tracking your own goals, health, psychology, self-improvement - filing journal entries,
articles, podcast notes, and building up a structured picture of yourself over time.
Research: going deep on a topic over weeks or months - reading papers, articles, reports, and
incrementally building a comprehensive wiki with an evolving thesis.
Reading a book: filing each chapter as you go, building out pages for characters, themes, plot
threads, and how they connect. By the end you have a rich companion wiki. Think of fan wikis like
Tolkien Gateway - thousands of interlinked pages covering characters, places, events, languages,
built by a community of volunteers over years. You could build something like that personally as you
read, with the LLM doing all the cross-referencing and maintenance.
Business/team: an internal wiki maintained by LLMs, fed by Slack threads, meeting transcripts,
project documents, customer calls. Possibly with humans in the loop reviewing updates. The wiki
stays current because the LLM does the maintenance that no one on the team wants to do.
Competitive analysis, due diligence, trip planning, course notes, hobby deep-dives - anything where
you're accumulating knowledge over time and want it organized rather than scattered.

Architecture
There are three layers:
Raw sources - your curated collection of source documents. Articles, papers, images, data files.
These are immutable - the LLM reads from them but never modifies them. This is your source of truth.
The wiki - a directory of LLM-generated markdown files. Summaries, entity pages, concept pages,
comparisons, an overview, a synthesis. The LLM owns this layer entirely. It creates pages, updates
them when new sources arrive, maintains cross-references, and keeps everything consistent. You read
it; the LLM writes it.
The schema - a document (e.g. CLAUDE.md for Claude Code or AGENTS.md for Codex) that tells the LLM
how the wiki is structured, what the conventions are, and what workflows to follow when ingesting
sources, answering questions, or maintaining the wiki. This is the key configuration file - it's
what makes the LLM a disciplined wiki maintainer rather than a generic chatbot. You and the LLM
co-evolve this over time as you figure out what works for your domain.
Operations
Ingest. You drop a new source into the raw collection and tell the LLM to process it. An example
flow: the LLM reads the source, discusses key takeaways with you, writes a summary page in the wiki,
updates the index, updates relevant entity and concept pages across the wiki, and appends an entry
to the log. A single source might touch 10-15 wiki pages. Personally I prefer to ingest sources one
at a time and stay involved - I read the summaries, check the updates, and guide the LLM on what to
emphasize. But you could also batch-ingest many sources at once with less supervision. It's up to
you to develop the workflow that fits your style and document it in the schema for future sessions.
Query. You ask questions against the wiki. The LLM searches for relevant pages, reads them, and
synthesizes an answer with citations. Answers can take different forms depending on the question - a
markdown page, a comparison table, a slide deck (Marp), a chart (matplotlib), a canvas. The
important insight: good answers can be filed back into the wiki as new pages. A comparison you asked
for, an analysis, a connection you discovered - these are valuable and shouldn't disappear into chat
history. This way your explorations compound in the knowledge base just like ingested sources do.
Lint. Periodically, ask the LLM to health-check the wiki. Look for: contradictions between pages,
stale claims that newer sources have superseded, orphan pages with no inbound links, important
concepts mentioned but lacking their own page, missing cross-references, data gaps that could be
filled with a web search. The LLM is good at suggesting new questions to investigate and new sources
to look for. This keeps the wiki healthy as it grows.

Indexing and logging
Two special files help the LLM (and you) navigate the wiki as it grows. They serve different
purposes:
index.md is content-oriented. It's a catalog of everything in the wiki - each page listed with a
link, a one-line summary, and optionally metadata like date or source count. Organized by category
(entities, concepts, sources, etc.). The LLM updates it on every ingest. When answering a query, the
LLM reads the index first to find relevant pages, then drills into them. This works surprisingly
well at moderate scale (~100 sources, ~hundreds of pages) and avoids the need for embedding-based RAG
infrastructure.
log.md is chronological. It's an append-only record of what happened and when - ingests, queries,
lint passes. A useful tip: if each entry starts with a consistent prefix (e.g. ## [2026-04-02]
ingest | Article Title), the log becomes parseable with simple unix tools - grep "^## \[" log.md |
tail -5 gives you the last 5 entries. The log gives you a timeline of the wiki's evolution and helps
the LLM understand what's been done recently.

Optional: CLI tools
At some point you may want to build small tools that help the LLM operate on the wiki more
efficiently. A search engine over the wiki pages is the most obvious one - at small scale the index
file is enough, but as the wiki grows you want proper search. qmd is a good option: it's a local
search engine for markdown files with hybrid BM25/vector search and LLM re-ranking, all on-device.
It has both a CLI (so the LLM can shell out to it) and an MCP server (so the LLM can use it as a
native tool). You could also build something simpler yourself - the LLM can help you vibe-code a
naive search script as the need arises.

Tips and tricks
Obsidian Web Clipper is a browser extension that converts web articles to markdown. Very useful for
quickly getting sources into your raw collection.
Download images locally. In Obsidian Settings -> Files and links, set "Attachment folder path" to a
fixed directory (e.g. raw/assets/). Then in Settings -> Hotkeys, search for "Download" to find
"Download attachments for current file" and bind it to a hotkey (e.g. Ctrl+Shift+D). After clipping
an article, hit the hotkey and all images get downloaded to local disk. This is optional but useful
- it lets the LLM view and reference images directly instead of relying on URLs that may break. Note
that LLMs can't natively read markdown with inline images in one pass - the workaround is to have the
LLM read the text first, then view some or all of the referenced images separately to gain additional
context. It's a bit clunky but works well enough.
Obsidian's graph view is the best way to see the shape of your wiki - what's connected to what, which
pages are hubs, which are orphans.
Marp is a markdown-based slide deck format. Obsidian has a plugin for it. Useful for generating
presentations directly from wiki content.
Dataview is an Obsidian plugin that runs queries over page frontmatter. If your LLM adds YAML
frontmatter to wiki pages (tags, dates, source counts), Dataview can generate dynamic tables and
lists.
The wiki is just a git repo of markdown files. You get version history, branching, and collaboration
for free.

Why this works
The tedious part of maintaining a knowledge base is not the reading or the thinking - it's the
bookkeeping. Updating cross-references, keeping summaries current, noting when new data contradicts
old claims, maintaining consistency across dozens of pages. Humans abandon wikis because the
maintenance burden grows faster than the value. LLMs don't get bored, don't forget to update a
cross-reference, and can touch 15 files in one pass. The wiki stays maintained because the cost of
maintenance is near zero.
The human's job is to curate sources, direct the analysis, ask good questions, and think about what
it all means. The LLM's job is everything else.
The idea is related in spirit to Vannevar Bush's Memex (1945) - a personal, curated knowledge store
with associative trails between documents. Bush's vision was closer to this than to what the web
became: private, actively curated, with the connections between documents as valuable as the
documents themselves. The part he couldn't solve was who does the maintenance. The LLM handles that.

Note
This document is intentionally abstract. It describes the idea, not a specific implementation. The
exact directory structure, the schema conventions, the page formats, the tooling - all of that will
depend on your domain, your preferences, and your LLM of choice. Everything mentioned above is
optional and modular - pick what's useful, ignore what isn't. For example: your sources might be
text-only, so you don't need image handling at all. Your wiki might be small enough that the index
file is all you need, no search engine required. You might not care about slide decks and just want
markdown pages. You might want a completely different set of output formats. The right way to use
this is to share it with your LLM agent and work together to instantiate a version that fits your
needs. The document's only job is to communicate the pattern. Your LLM can figure out the rest.
