# Sources and notes
Compiled 2026-11-10 (America/Chicago). Tags: [official] [study] [practitioner] [vendor-blog]. Some sources are single-vendor; the skill text marks confidence.

## 1. The video
"The 7-Step Website System Agencies Don't Want You To Know ($934k in 90 Days)", Todd Anderson (Cascade Web Solutions / SEO for the Trades), https://youtu.be/_SI9DsKzkxc, 2079 s (~34.7 min). Transcript obtained (youtube-transcript-api, 46.9k chars) + description. Results are the creator's own claim (fence client, DFW, $934,685 in 90 days, 140 jobs, $6,676 avg ticket); not independently verified.
Top 8 concepts:
1. Competitor research first: money keyword (service + "near me"), grid scan (Local Dominator/Local Falcon), audit the page each top-3 GBP links to (keywords, review velocity, footer links, anchors, page count), then "be chameleonic".
2. Upside-down tree structure: homepage on top; 1 GBP -> homepage; many GBPs -> own city pages; city-service URLs; every page within 2-3 clicks.
3. Homepage is the strongest page: keywords in H1/H2s, every page links up, local/press/charity links point to it.
4. Service pages (authority, not city-specific) vs service-location pages (1 service + 1 city; GBP links here); sub-service city pages after 6-12 per metro.
5. Location page formula: service + city in title, sticky Call Now nav, hero form, service/city through H2s, reviews, FAQs, past jobs.
6. Neighborhood pages with real CRM/technician proof, chosen by range not search volume, no zip codes; freshness.
7. Roll out in batches of 5-10, submit to GSC, confirm indexing, wait 2-4 weeks, measure, repeat.
8. New GBP in each target market + keyword density matching competitors + schema "doubling" keywords + 30-50 location pages per metro.
Outdated or risky (replaced in SKILL.md section 10): 50-80 keywords/page quota and schema keyword doubling (keyword stuffing); footer link blocks; GBP "in each target market" (one per real staffed location; virtual offices ineligible; overlapping service areas risk suspension); keywords in business name; 30-50 location pages per metro (doorway/scaled-content risk); FAQ schema as keyword count (FAQ rich result removed May 2026); links only to homepage (oversimplified); no AEO, no JS-rendering/crawler guidance, no review/GBP-category/services ranking factors.

## 2. Google and platform docs [official]
- AI features guide: https://developers.google.com/search/docs/fundamentals/ai-optimization-guide
- Search updates (FAQ rich result removal): https://developers.google.com/search/updates
- GBP guidelines: https://support.google.com/business/answer/3038177
- Core Web Vitals: https://web.dev/articles/vitals
- Bing Webmaster Tools AI Performance: https://blogs.bing.com/webmaster/2026/2/Introducing-AI-Performance-in-Bing-Webmaster-Tools-Public-Preview/ ; https://www2.bing.com/webmasters/help/ai-performance-9f8e7d6c ; https://blogs.bing.com/search/2026/6/New-AI-Visibility-Insights-in-Bing-Webmaster-Tools-Intents-Topics-Citation-Share-Compare/
- OpenAI crawlers (OAI-SearchBot, GPTBot, ChatGPT-User): https://platform.openai.com/docs/bots
- Perplexity crawlers (PerplexityBot, Perplexity-User): https://docs.perplexity.ai/guides/bots
- Anthropic crawlers (ClaudeBot, Claude-SearchBot, Claude-User): https://support.claude.com/en/articles/8896518-does-anthropic-crawl-data-from-the-web-and-how-can-site-owners-block-the-crawler ; https://searchengineland.com/anthropic-claude-bots-470171
- xAI search tools (Grok web + X search): https://docs.x.ai/docs/guides/tools/search-tools
- Cloudflare Markdown for Agents: https://developers.cloudflare.com/fundamentals/reference/markdown-for-agents/
- Google UCP (agentic checkout in AI Mode/Gemini, limited US pilot): https://support.google.com/merchants/answer/16837055 ; https://developers.google.com/merchant/ucp/guides/merchant-center/integration
- WebMCP (Chrome Labs, experimental): https://googlechromelabs.github.io/webmcp-tools/demos/explainer/

## 3. Studies and data
- arXiv 2610.15033, What Drives AI Citations (fan-out retrieval vs model memory): https://arxiv.org/abs/2610.15033 ; geoSurge summary https://geosurge.ai/posts/model-memory-predicts-which-brands-get-searched
- Ahrefs, ChatGPT query fan-out (15M queries): https://ahrefs.com/blog/query-fan-out-chatgpt/
- Ahrefs, llms.txt study (97% unread, 137k domains): https://ahrefs.com/blog/llmstxt-study/
- Ahrefs, schema and AI citations (1,885 pages): https://ahrefs.com/blog/schema-ai-citations/
- Ahrefs brand mentions vs backlinks (via SEL): https://searchengineland.com/why-backlinks-alone-wont-save-big-brands-in-ai-search-500637
- Ahrefs most-cited domains in Grok (Jun 2026): https://ahrefs.com/blog/most-cited-domains-grok/
- Vercel + MERJ, AI crawlers and JavaScript (Dec 2024; not re-verified 2026): https://vercel.com/blog/the-rise-of-the-ai-crawler
- Surfer, 38% of AIO citations in first 100 words (100k placements, Jun 2026): https://surfer.ai/blog/ai-citations-first-100-words/ ; AIO study 405k searches: https://surfer.ai/blog/ai-overviews-study/
- Semrush, content optimization for AI search (correlational): https://www.semrush.com/blog/content-optimization-ai-search-study/ ; AI Visibility data: https://www.semrush.com/kb/1607-semrush-ai-visibility-data
- MaxAEO, 3,200 cited passages (vendor, B2B-heavy): https://maxaeo.ai/blog/what-content-ai-quotes-most/
- Format-intent summary citing Ahrefs, Seer (5.47M queries, AIO triggers 95.4% of comparison queries; ChatGPT listicle citations -30% m/m Dec-Jan) and Kevin Indig (1.2M ChatGPT responses; 44.2% from first 30% of page; 40-60 word capsules 72.4%) , secondary source: https://ibrahimfurkanozcelik.com/writing/format-intent-grid-ai-citations
- Profound, once-a-day sampling methodology: https://www.tryprofound.com/blog/is-once-a-day-enough ; methodology transparency review https://machinerelations.ai/research/ai-visibility-methodology-transparency-benchmark-2026
- SOCi / Search Engine Land, AI local visibility 2026: https://searchengineland.com/ai-local-visibility-report-2026-468085
- Steady Demand, AIO vs AI Mode local citations: https://www.steadydemand.com/ai-overviews-and-ai-mode-both-cite-local-businesses-in-almost-opposite-ways-ai-optimization-is-different-for-each/
- Search Engine Land, Gemini local citations: https://searchengineland.com/business-websites-gemini-citations-local-ai-search-study-485506
- Yext, 6.8M AI citations: https://www.yext.com/research/articles/ai-citations-user-locations-query-context/
- Whitespark local ranking factors 2026: https://whitespark.ca/local-search-ranking-factors/ ; AI Mode for local guide: https://whitespark.ca/guides/whitesparks-guide-to-googles-ai-mode-for-local-businesses/
- Grok citation studies: https://www.sorank.com/data/grok-citation-study ; https://cuescout.com/blog/what-grok-actually-cites ; https://www.sorank.com/data/social-media-ai-citation-study
- Agent-readiness guides (low confidence): https://surfingdog.ai/guides/ai-assistant-bookings/ ; https://eyetoad.com/blog/agent-cards-mcp-llms-txt-for-local-business/ ; https://kovmere.com/resources/how-to-structure-a-website-so-ai-agents-can-complete-bookings

## 4. X posts (public x tools; X search has no engagement filter, so posts were found via from: queries on known practitioners)
- Cyrus Shepard https://x.com/CyrusShepard/status/2054249189253726515 ; https://x.com/CyrusShepard/status/2054625722107674870
- Joy Hawkins https://x.com/JoyanneHawkins/status/2052796547063042174 ; https://x.com/JoyanneHawkins/status/2069497107141050790 ; https://x.com/JoyanneHawkins/status/2116206906414899629
- Koray Tugberk Gubur https://x.com/KorayGubur/status/2072056709095604612
- Aleyda Solis https://x.com/aleyda/status/2061195755734618549 ; "what it's called doesn't matter" https://x.com/aleyda/status/2056063884914733528 ; Semrush AI Visibility Index (ChatGPT vs AI Mode sources) https://x.com/aleyda/status/2055275163176820820 ; brands vs referees https://x.com/aleyda/status/2082418441508520417 ; Reddit/YouTube cited vs referral traffic https://x.com/aleyda/status/2079284820253790436 ; AI tracking mistakes https://x.com/aleyda/status/2044819835490632131
- Glenn Gabe https://x.com/glenngabe/status/2053883924980326821
- Lily Ray https://x.com/lilyraynyc/status/2040171708556984593 ; https://x.com/lilyraynyc/status/2117726051019506170
- Semrush (Google AI guide summary, May 15 2026) https://x.com/semrush/status/2087503115939348736 ; AI Mode agentic restaurant booking https://x.com/semrush/status/2054910877095059543 ; CEP experiment https://x.com/semrush/status/2093377343121186878
- Reddit r/localseo: https://www.reddit.com/r/localseo/comments/1v9uop2/aeogeo_is_just_good_localseo/

## 5. Known gaps / honesty notes
- PageSpeed Insights path in scripts/teardown.py was not verified (keyless quota returned HTTP 429); set PSI_KEY.
- JS-rendering evidence for AI crawlers is from Dec 2024; Copilot and Grok crawlers unmeasured.
- Seer, BrightEdge and Profound primary reports were only seen via secondary summaries or methodology posts; check originals before quoting to clients.
- Most citation studies are vendor-run and correlational; retest on the client's own prompt set.


---

# Appendix: scripts/aeo-check.py

Save as `scripts/aeo-check.py`.

```python
#!/usr/bin/env python3
"""AEO readiness check for ONE public URL (stdlib; optional headless Chrome for the JS test).
Usage:  python3 aeo-check.py https://example.com/page [--json out.json] [--no-render] [--ua-test]
Checks: robots.txt rules for AI retrieval + training bots, llms.txt/llms-full.txt, JSON-LD (entity types, sameAs),
        raw-HTML vs rendered-text ratio (is content visible without JS?), answer blocks (question H2/H3 + 25-80 word answers),
        FAQ/lists/tables, stats, freshness + author signals. Prints an automated sub-score out of 60
        (the other 40 points of the 100-pt AEO scorecard are manual, see references/aeo-frontier.md).
Public pages only. --ua-test sends requests with AI-bot user agents: use on sites you own/manage only.
"""
import argparse, gzip, json, re, shutil, subprocess, sys, time, urllib.parse, urllib.request, urllib.error
from html.parser import HTMLParser
from urllib.robotparser import RobotFileParser

UA = "AEOCheck/1.0 (+readiness audit; public pages only)"
RETRIEVAL = ["OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "Claude-SearchBot", "Claude-User",
             "Googlebot", "Bingbot", "Applebot"]
TRAINING = ["GPTBot", "ClaudeBot", "Google-Extended", "Applebot-Extended", "CCBot", "Meta-ExternalAgent", "Bytespider"]
QSTART = re.compile(r"^(who|what|when|where|why|how|which|can|could|do|does|did|is|are|should|will|am|why|how much|how long|how many)\b", re.I)

def fetch(url, ua=UA, timeout=20):
    req = urllib.request.Request(url, headers={"User-Agent": ua, "Accept-Encoding": "gzip", "Accept": "text/html,*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        d = r.read()
        if d[:2] == b"\x1f\x8b": d = gzip.decompress(d)
        return r.status, dict(r.headers), d.decode(r.headers.get_content_charset() or "utf-8", "replace")

class Blocks(HTMLParser):
    """Collect visible text, headings, paragraphs after headings, lists, tables, ld+json, details."""
    def __init__(s):
        super().__init__(convert_charrefs=True)
        s.skip = 0; s.text = []; s.ld = []; s.in_ld = False; s.ldbuf = ""; s.cur = None; s.buf = ""
        s.blocks = []  # (tag, text)
        s.lists = 0; s.tables = 0; s.details = 0; s.meta = {}; s.time_tags = []; s.rel_author = False
        s.scripts = 0; s.script_bytes = 0; s.root_empty = False; s.title = ""; s.in_title = False; s.imgs = 0; s.imgs_alt = 0
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "title": s.in_title = True
        elif t == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k: s.meta[k] = a.get("content", "")
        elif t == "script":
            if (a.get("type") or "").lower() == "application/ld+json": s.in_ld = True; s.ldbuf = ""
            else: s.skip += 1; s.scripts += 1
        elif t in ("style", "noscript", "svg", "template"): s.skip += 1
        elif t in ("h1", "h2", "h3", "p", "li", "td", "th", "summary", "blockquote"): s.cur = t; s.buf = ""
        elif t in ("ul", "ol"): s.lists += 1
        elif t == "table": s.tables += 1
        elif t == "details": s.details += 1
        elif t == "time": s.time_tags.append(a.get("datetime", ""))
        elif t == "a" and "author" in (a.get("rel") or ""): s.rel_author = True
        elif t == "img":
            s.imgs += 1
            if (a.get("alt") or "").strip(): s.imgs_alt += 1
        elif t == "div" and a.get("id") in ("root", "app", "__next", "__nuxt") : s.root_id = a.get("id")
    def handle_endtag(s, t):
        if t == "title": s.in_title = False
        elif t == "script":
            if s.in_ld: s.in_ld = False; s.ld.append(s.ldbuf)
            elif s.skip: s.skip -= 1
        elif t in ("style", "noscript", "svg", "template") and s.skip: s.skip -= 1
        elif s.cur and t == s.cur:
            x = re.sub(r"\s+", " ", s.buf).strip()
            if x: s.blocks.append((t, x))
            s.cur = None
    def handle_data(s, d):
        if s.in_title: s.title += d
        if s.in_ld: s.ldbuf += d; return
        if s.skip: s.script_bytes += len(d); return
        if s.cur: s.buf += d
        s.text.append(d)

def words(txt): return len(re.findall(r"\b[\w'’%$.-]+\b", txt))

def parse(html):
    p = Blocks(); p.feed(html)
    text = re.sub(r"\s+", " ", " ".join(p.text)).strip()
    return p, text

def ld_info(blobs):
    types, same, names = set(), [], set(); bad = 0; faq = 0
    def walk(o):
        nonlocal faq
        if isinstance(o, dict):
            t = o.get("@type")
            if t: [types.add(x) for x in (t if isinstance(t, list) else [t])]
            if t == "Question": faq += 1
            if "sameAs" in o: same.extend(o["sameAs"] if isinstance(o["sameAs"], list) else [o["sameAs"]])
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    for b in blobs:
        try: walk(json.loads(b))
        except Exception: bad += 1
    return sorted(types), same, bad, faq

def robots_report(root):
    out = {"found": False, "rules": {}, "sitemaps": [], "raw_has_ai_section": False}
    txt = ""; out["fetch"] = "ok"
    for attempt in range(3):
        try: _, _, txt = fetch(root + "/robots.txt", timeout=25); break
        except urllib.error.HTTPError as e: out["fetch"] = f"HTTP {e.code}"; break   # 404 = no robots.txt = everything allowed
        except Exception as e: out["fetch"] = "FAILED: " + str(e)[:60]; time.sleep(2)
    if txt: out["found"] = True
    rp = RobotFileParser(); rp.parse(txt.splitlines())
    out["sitemaps"] = [l.split(":", 1)[1].strip() for l in txt.splitlines() if l.lower().startswith("sitemap:")]
    out["raw_has_ai_section"] = bool(re.search(r"gptbot|oai-searchbot|claude|perplexity|google-extended|ccbot", txt, re.I))
    for b in RETRIEVAL + TRAINING:
        out["rules"][b] = ("allowed" if rp.can_fetch(b, root + "/") else "BLOCKED") if txt else ("UNKNOWN (robots fetch failed, re-run)" if out["fetch"].startswith("FAILED") else "no robots.txt (allowed)")
    return out

def head_status(url):
    try:
        s, h, body = fetch(url); return {"status": s, "bytes": len(body), "starts": body[:80].replace("\n", " ")}
    except urllib.error.HTTPError as e: return {"status": e.code}
    except Exception as e: return {"status": "error", "err": str(e)[:60]}

def rendered_text(url, timeout=45):
    chrome = shutil.which("google-chrome") or shutil.which("chromium") or shutil.which("chromium-browser")
    if not chrome: return None, "no headless Chrome found (install Chrome/Playwright for the JS test)"
    try:
        r = subprocess.run([chrome, "--headless=new", "--no-sandbox", "--disable-gpu", "--virtual-time-budget=8000",
                            "--dump-dom", url], capture_output=True, text=True, timeout=timeout)
        return r.stdout, None if r.stdout else (r.stderr[-120:] or "empty DOM")
    except Exception as e: return None, str(e)[:100]

def answer_blocks(blocks):
    q = 0; good = 0; ans = []
    for i, (t, x) in enumerate(blocks):
        if t in ("h2", "h3") and (x.rstrip().endswith("?") or QSTART.match(x)):
            q += 1
            for t2, x2 in blocks[i + 1:i + 4]:
                if t2 == "p":
                    n = words(x2); ans.append(n)
                    if 25 <= n <= 80: good += 1
                    break
    return q, good, ans

def main():
    ap = argparse.ArgumentParser(); ap.add_argument("url"); ap.add_argument("--json"); ap.add_argument("--no-render", action="store_true")
    ap.add_argument("--ua-test", action="store_true", help="fetch with AI-bot UAs (own sites only)")
    a = ap.parse_args()
    url = a.url if a.url.startswith("http") else "https://" + a.url
    pu = urllib.parse.urlparse(url); root = f"{pu.scheme}://{pu.netloc}"
    R = {"url": url, "checked": time.strftime("%Y-%m-%d %H:%M")}
    st, hd, html = fetch(url); R["status"] = st
    p, raw_text = parse(html); raw_words = words(raw_text)
    R["robots"] = robots_report(root)
    time.sleep(1); R["llms_txt"] = head_status(root + "/llms.txt")
    time.sleep(1); R["llms_full_txt"] = head_status(root + "/llms-full.txt")
    types, same, bad, faqq = ld_info(p.ld)
    R["schema"] = {"types": types, "sameAs_count": len(same), "jsonld_errors": bad, "faq_questions": faqq}
    # JS visibility
    rendered_words = None; note = None
    if not a.no_render:
        dom, note = rendered_text(url)
        if dom:
            rp, rt = parse(dom); rendered_words = words(rt)
    ratio = round(raw_words / rendered_words, 2) if rendered_words else None
    R["js_visibility"] = {"raw_html_words": raw_words, "rendered_words": rendered_words, "raw_to_rendered": ratio,
                          "script_tags": p.scripts, "note": note,
                          "empty_shell_warning": (ratio is not None and ratio < 0.6) or (rendered_words is None and raw_words < 120) or raw_words < 30}
    q, good, ans = answer_blocks(p.blocks)
    body = " ".join(x for _, x in p.blocks)
    stats = len(re.findall(r"\b\d[\d,.]*\s?(%|percent|years|jobs|reviews|\+|x\b)|\$\s?\d", body))
    first100 = " ".join(raw_text.split()[:100])
    pub = bool(p.time_tags) or bool(re.search(r"(updated|published|last reviewed)[:\s]+\w+", raw_text, re.I)) \
        or bool(re.search(r'"date(Published|Modified)"', " ".join(p.ld)))
    author = p.rel_author or bool(re.search(r"\bby\s+[A-Z][a-z]+\s+[A-Z][a-z]+|\"author\"", raw_text + " ".join(p.ld)))
    R["answer_structure"] = {"h1": [x for t, x in p.blocks if t == "h1"][:2],
                             "h2_h3_count": sum(1 for t, _ in p.blocks if t in ("h2", "h3")),
                             "question_headings": q, "answers_25_80_words": good, "answer_word_counts": ans[:15],
                             "lists": p.lists, "tables": p.tables, "details_accordions": p.details,
                             "stat_like_facts": stats, "has_date_signal": pub, "has_author_signal": author,
                             "meta_description": bool(p.meta.get("description")), "title": p.title.strip()[:90],
                             "first_100_words_sample": first100[:200]}
    if a.ua_test:
        R["ua_test"] = {}
        for ua in ("OAI-SearchBot/1.4", "PerplexityBot/1.0", "ClaudeBot/1.0", "GPTBot/1.4"):
            try:
                time.sleep(1); s, _, b = fetch(url, ua=f"Mozilla/5.0 (compatible; {ua})"); R["ua_test"][ua] = {"status": s, "bytes": len(b)}
            except urllib.error.HTTPError as e: R["ua_test"][ua] = {"status": e.code}
            except Exception as e: R["ua_test"][ua] = {"status": "error"}
    # ---- automated score (60) ----
    S = {}; rules = R["robots"]["rules"]
    ret_ok = [b for b in ("OAI-SearchBot", "PerplexityBot", "Claude-SearchBot", "Googlebot", "Bingbot") if not rules[b].startswith("BLOCKED")]
    S["crawler_access (0-15)"] = round(15 * len(ret_ok) / 5)
    js = R["js_visibility"]
    S["content_in_raw_html (0-15)"] = 0 if js["empty_shell_warning"] else (15 if (ratio is None and raw_words >= 300) or (ratio and ratio >= 0.9) else 8)
    ents = {"Organization", "LocalBusiness", "Person", "WebSite"} | {t for t in types if t.endswith("Business") or t in ("Plumber", "Dentist", "Attorney", "HVACBusiness", "Electrician", "RoofingContractor", "MedicalBusiness", "DaySpa", "LegalService", "Store")}
    has_ent = any(t in ents for t in types)
    S["entity_schema (0-10)"] = (4 if has_ent else 0) + (3 if len(same) >= 3 else (1 if same else 0)) + (3 if any(t in types for t in ("Service", "Product", "Article", "FAQPage", "BreadcrumbList")) and not bad else 0)
    S["answer_blocks (0-12)"] = min(12, (4 if q >= 3 else (2 if q >= 1 else 0)) + (4 if good >= 3 else (2 if good >= 1 else 0)) + (2 if p.lists or p.tables else 0) + (2 if stats >= 3 else 0))
    S["freshness_authorship (0-8)"] = (4 if pub else 0) + (4 if author else 0)
    R["automated_score_of_60"] = sum(S.values()); R["score_detail"] = S
    fl = []
    if js["empty_shell_warning"]: fl.append("Content missing from raw HTML: AI crawlers (GPTBot, ClaudeBot, PerplexityBot) do not run JS. Server-render it.")
    for b in ("OAI-SearchBot", "PerplexityBot", "Claude-SearchBot", "Bingbot", "Googlebot"):
        if rules[b].startswith("BLOCKED"): fl.append(f"{b} is blocked in robots.txt (retrieval bot): lose AI search visibility.")
    if R["robots"]["fetch"].startswith("FAILED"): fl.append("robots.txt fetch failed: robots results are UNKNOWN, re-run.")
    if not has_ent: fl.append("No Organization/LocalBusiness JSON-LD found.")
    if has_ent and len(same) < 3: fl.append("Add sameAs links (GBP, LinkedIn, Facebook, Yelp, industry directories).")
    if q == 0: fl.append("No question-shaped H2/H3 found.")
    elif good == 0: fl.append("Question headings exist but none is followed by a 25-80 word direct answer paragraph.")
    if not pub: fl.append("No visible published/updated date.")
    if not author: fl.append("No author/credential signal.")
    if R["llms_txt"].get("status") != 200: fl.append("No llms.txt (optional, low priority; no proven AI-search effect).")
    R["flags"] = fl
    if a.json: json.dump(R, open(a.json, "w"), indent=2)
    print(f"AEO check: {url}\n  robots: " + ", ".join(f"{b}={rules[b].split()[0].lower()}" for b in RETRIEVAL[:6]) +
          "\n  training: " + ", ".join(f"{b}={rules[b].split()[0].lower()}" for b in TRAINING[:4]) +
          f"\n  llms.txt={R['llms_txt'].get('status')} llms-full.txt={R['llms_full_txt'].get('status')}"
          f"\n  schema types={types} sameAs={len(same)}"
          f"\n  raw words={raw_words} rendered words={rendered_words} ratio={ratio} {('('+note+')') if note else ''}"
          f"\n  question headings={q} answers(25-80w)={good} lists={p.lists} tables={p.tables} stats={stats} date={pub} author={author}"
          f"\n  AUTOMATED SCORE {R['automated_score_of_60']}/60  {S}")
    for f in fl: print("  FLAG:", f)
    return R

if __name__ == "__main__":
    main()

```


---

# Appendix: scripts/teardown.py

Save as `scripts/teardown.py`.

```python
#!/usr/bin/env python3
"""Competitor teardown: public pages only, robots.txt respected, rate limited.
Usage:
  python3 teardown.py https://a.com https://b.com/ https://c.com --out out/hvac-stl
  python3 teardown.py --file urls.txt --extra 5 --psi --out out/x
Env: PSI_KEY (optional PageSpeed API key; the API also works without one at low quota).
Outputs: <out>.json and <out>.md. Stdlib only (Python 3.8+).
Ethics: analyze structure and patterns. Never copy text, images or branding.
"""
import argparse, json, os, re, sys, time, gzip, urllib.request, urllib.parse, urllib.error
from html.parser import HTMLParser
from urllib.robotparser import RobotFileParser

UA = "TeardownBot/1.0 (+competitor structure audit; public pages only)"
TRUST = ["licensed", "insured", "bonded", "bbb", "guarantee", "warranty", "award", "certified",
         "years in business", "since 19", "since 20", "family owned", "family-owned", "5-star",
         "5 star", "reviews", "nate", "epa", "a+ rating", "accredited", "board certified"]
CTA = ["call now", "call us", "get a quote", "free estimate", "book now", "book online",
       "schedule", "request", "contact us", "get started", "free consultation"]

def fetch(url, timeout=20, binary=False):
    req = urllib.request.Request(url, headers={"User-Agent": UA, "Accept-Encoding": "gzip",
                                               "Accept": "text/html,application/xml,*/*"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        data = r.read()
        if r.headers.get("Content-Encoding") == "gzip" or data[:2] == b"\x1f\x8b":
            data = gzip.decompress(data)
        return r.status, dict(r.headers), data if binary else data.decode(r.headers.get_content_charset() or "utf-8", "replace")

class P(HTMLParser):
    def __init__(s, base):
        super().__init__(convert_charrefs=True)
        s.base = base; s.title = ""; s.meta = {}; s.h = {"h1": [], "h2": [], "h3": []}
        s.links = []; s.ldjson = []; s.text = []; s.cur = None; s.skip = 0
        s.in_title = False; s.in_ld = False; s.ld = ""; s.canon = None; s.forms = 0; s.imgs = 0; s.imgs_noalt = 0; s.buf = ""
    def handle_starttag(s, t, a):
        a = dict(a)
        if t == "title": s.in_title = True
        elif t == "meta":
            k = (a.get("name") or a.get("property") or "").lower()
            if k: s.meta[k] = a.get("content", "")
        elif t == "link" and (a.get("rel") or "").lower() == "canonical": s.canon = a.get("href")
        elif t == "script":
            if (a.get("type") or "").lower() == "application/ld+json": s.in_ld = True; s.ld = ""
            else: s.skip += 1
        elif t in ("style", "noscript", "svg"): s.skip += 1
        elif t in s.h: s.cur = t; s.buf = ""
        elif t == "a" and a.get("href"): s.links.append((urllib.parse.urljoin(s.base, a["href"]), ""))
        elif t == "form": s.forms += 1
        elif t == "img":
            s.imgs += 1
            if not (a.get("alt") or "").strip(): s.imgs_noalt += 1
    def handle_endtag(s, t):
        if t == "title": s.in_title = False
        elif t == "script":
            if s.in_ld: s.in_ld = False; s.ldjson.append(s.ld)
            elif s.skip: s.skip -= 1
        elif t in ("style", "noscript", "svg") and s.skip: s.skip -= 1
        elif s.cur and t == s.cur:
            s.h[t].append(re.sub(r"\s+", " ", s.buf).strip()); s.cur = None
    def handle_data(s, d):
        if s.in_title: s.title += d
        if s.in_ld: s.ld += d; return
        if s.skip: return
        if s.cur: s.buf += d
        s.text.append(d)

def schema_types(blobs):
    types, faq_q = [], 0
    def walk(o):
        nonlocal faq_q
        if isinstance(o, dict):
            t = o.get("@type")
            if t: types.extend(t if isinstance(t, list) else [t])
            if t == "Question": faq_q += 1
            for v in o.values(): walk(v)
        elif isinstance(o, list):
            for v in o: walk(v)
    bad = 0
    for b in blobs:
        try: walk(json.loads(b))
        except Exception: bad += 1
    return sorted(set(types)), faq_q, bad

def analyze(url, html):
    p = P(url); p.feed(html)
    text = re.sub(r"\s+", " ", " ".join(p.text)).strip()
    low = text.lower()
    host = urllib.parse.urlparse(url).netloc.replace("www.", "")
    internal, external = set(), set()
    for h, _ in p.links:
        pu = urllib.parse.urlparse(h)
        if pu.scheme not in ("http", "https"): continue
        h = h.split("#")[0]
        (internal if pu.netloc.replace("www.", "") == host else external).add(h)
    types, faq_q, bad = schema_types(p.ldjson)
    heads = " ".join(sum(p.h.values(), [])).lower()
    return {
        "url": url, "title": p.title.strip(), "title_len": len(p.title.strip()),
        "meta_description": p.meta.get("description", ""), "canonical": p.canon,
        "robots_meta": p.meta.get("robots"), "h1": p.h["h1"], "h2": p.h["h2"][:25], "h3": p.h["h3"][:25],
        "word_count": len(text.split()), "schema_types": types, "faq_schema_questions": faq_q,
        "jsonld_blocks": len(p.ldjson), "jsonld_parse_errors": bad,
        "internal_links": len(internal), "external_links": len(external),
        "internal_sample": sorted(internal)[:60],
        "tel_links": len([h for h, _ in p.links if h.startswith("tel:")]),
        "forms": p.forms, "images": p.imgs, "images_missing_alt": p.imgs_noalt,
        "faq_in_headings": bool(re.search(r"faq|frequently asked|questions", heads)),
        "trust_hits": sorted({k for k in TRUST if k in low}),
        "cta_hits": sorted({k for k in CTA if k in low}),
        "og_image": bool(p.meta.get("og:image")),
        "date_modified": next((m for m in re.findall(r'"dateModified"\s*:\s*"([^"]+)"', " ".join(p.ldjson))), None),
    }

def sitemap_info(base, rp, delay):
    out = {"found": False, "url_count": 0, "silos": {}, "lastmod_newest": None, "lastmod_30d": 0, "sample": []}
    root = f"{urllib.parse.urlparse(base).scheme}://{urllib.parse.urlparse(base).netloc}"
    cands = []
    try:
        for line in rp_text(root).splitlines():
            if line.lower().startswith("sitemap:"): cands.append(line.split(":", 1)[1].strip())
    except Exception: pass
    cands += [root + "/sitemap.xml", root + "/sitemap_index.xml", root + "/wp-sitemap.xml"]
    seen, urls, lastmods, queue = set(), [], [], list(dict.fromkeys(cands))
    while queue and len(seen) < 12:
        sm = queue.pop(0)
        if sm in seen or not rp.can_fetch(UA, sm): continue
        seen.add(sm); time.sleep(delay)
        try: _, _, body = fetch(sm)
        except Exception: continue
        if "<urlset" in body or "<sitemapindex" in body: out["found"] = True
        if "<sitemapindex" in body:
            queue += re.findall(r"<loc>\s*([^<\s]+)\s*</loc>", body)
        else:
            for blk in re.findall(r"<url>(.*?)</url>", body, re.S):
                m = re.search(r"<loc>\s*([^<\s]+)\s*</loc>", blk)
                if m: urls.append(m.group(1))
                lm = re.search(r"<lastmod>\s*([^<\s]+)\s*</lastmod>", blk)
                if lm: lastmods.append(lm.group(1)[:10])
    out["url_count"] = len(urls)
    for u in urls:
        seg = [s for s in urllib.parse.urlparse(u).path.split("/") if s]
        k = "/" + seg[0] if len(seg) > 1 else "(top-level)"
        out["silos"][k] = out["silos"].get(k, 0) + 1
    out["silos"] = dict(sorted(out["silos"].items(), key=lambda x: -x[1])[:15])
    if lastmods:
        out["lastmod_newest"] = max(lastmods)
        cutoff = time.strftime("%Y-%m-%d", time.gmtime(time.time() - 30 * 86400))
        out["lastmod_30d"] = sum(1 for d in lastmods if d >= cutoff)
    out["sample"] = urls[:200]
    return out

_rt = {}
def rp_text(root):
    if root not in _rt:
        try: _rt[root] = fetch(root + "/robots.txt")[2]
        except Exception: _rt[root] = ""
    return _rt[root]

def psi(url, key, strategy="mobile"):
    q = {"url": url, "strategy": strategy, "category": "performance"}
    if key: q["key"] = key
    api = "https://www.googleapis.com/pagespeedonline/v5/runPagespeed?" + urllib.parse.urlencode(q)
    body = None
    for attempt in range(2):
        try: _, _, body = fetch(api, timeout=90); break
        except urllib.error.HTTPError as e:
            if e.code == 429 and attempt == 0: time.sleep(10); continue
            return {"error": f"HTTP {e.code} (shared keyless quota exhausted; set PSI_KEY, free from Google Cloud, or run pagespeed.web.dev by hand)"}
        except Exception as e: return {"error": str(e)[:120]}
    j = json.loads(body); lh = j.get("lighthouseResult", {}); a = lh.get("audits", {})
    f = j.get("loadingExperience", {}).get("metrics", {})
    g = lambda k: (f.get(k) or {}).get("percentile")
    return {"strategy": strategy,
            "perf_score": round((lh.get("categories", {}).get("performance", {}).get("score") or 0) * 100),
            "lab_lcp_s": round((a.get("largest-contentful-paint", {}).get("numericValue") or 0) / 1000, 2),
            "lab_cls": round(a.get("cumulative-layout-shift", {}).get("numericValue") or 0, 3),
            "lab_tbt_ms": round(a.get("total-blocking-time", {}).get("numericValue") or 0),
            "field_lcp_ms": g("LARGEST_CONTENTFUL_PAINT_MS"), "field_inp_ms": g("INTERACTION_TO_NEXT_PAINT"),
            "field_cls_x100": g("CUMULATIVE_LAYOUT_SHIFT_SCORE"),
            "field_overall": j.get("loadingExperience", {}).get("overall_category")}

def pattern_pages(urls):
    pats = {"service": r"service|repair|install|replace|cleaning|treatment|removal",
            "location": r"location|service-area|areas?-we-serve|city|-mo\b|-il\b|near-me|neighborhood",
            "blog": r"blog|news|article|guide|resources"}
    return {k: sum(1 for u in urls if re.search(v, u, re.I)) for k, v in pats.items()}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("urls", nargs="*"); ap.add_argument("--file"); ap.add_argument("--out", default="teardown")
    ap.add_argument("--delay", type=float, default=2.0, help="seconds between requests per run")
    ap.add_argument("--extra", type=int, default=0, help="also analyze N sample pages from each sitemap (service/location)")
    ap.add_argument("--psi", action="store_true", help="add PageSpeed Insights (mobile)")
    ap.add_argument("--no-sitemap", action="store_true")
    ap.add_argument("--aeo", action="store_true", help="add AEO pass per site via aeo-check.py (robots AI bots, JS visibility, answer blocks, schema/sameAs)")
    a = ap.parse_args()
    urls = list(a.urls)
    if a.file: urls += [l.strip() for l in open(a.file) if l.strip() and not l.startswith("#")]
    if not urls: ap.error("give at least one URL")
    key = os.environ.get("PSI_KEY"); res = []
    for u in urls:
        if not u.startswith("http"): u = "https://" + u
        root = "{0.scheme}://{0.netloc}".format(urllib.parse.urlparse(u))
        rp = RobotFileParser(); rp.parse(rp_text(root).splitlines())
        r = {"input": u}
        if not rp.can_fetch(UA, u):
            r["skipped"] = "blocked by robots.txt"; res.append(r); print("SKIP", u, "(robots.txt)"); continue
        try:
            time.sleep(a.delay); st, hd, html = fetch(u)
            r.update(analyze(u, html)); r["status"] = st; r["last_modified_header"] = hd.get("Last-Modified")
            r["server"] = hd.get("Server")
        except Exception as e:
            r["error"] = str(e)[:150]; res.append(r); print("ERR", u, r["error"]); continue
        crawl_delay = rp.crawl_delay(UA)
        if crawl_delay: a.delay = max(a.delay, float(crawl_delay))
        if not a.no_sitemap:
            r["sitemap"] = sitemap_info(u, rp, a.delay)
            r["sitemap"]["pattern_counts"] = pattern_pages(r["sitemap"]["sample"])
        if a.extra and r.get("sitemap", {}).get("sample"):
            pick = [x for x in r["sitemap"]["sample"] if re.search(r"service|repair|install|location|area|[a-z]+-[a-z]{2}\b", x, re.I)][: a.extra]
            r["extra_pages"] = []
            for x in pick:
                if not rp.can_fetch(UA, x): continue
                try:
                    time.sleep(a.delay); _, _, h2 = fetch(x); d = analyze(x, h2)
                    for k in ("internal_sample", "h3", "meta_description"): d.pop(k, None)
                    r["extra_pages"].append(d)
                except Exception as e: r["extra_pages"].append({"url": x, "error": str(e)[:100]})
        if a.psi:
            time.sleep(a.delay); r["pagespeed"] = psi(u, key)
        if a.aeo:
            try:
                import importlib.util, io, contextlib
                sp = importlib.util.spec_from_file_location("aeo_check", os.path.join(os.path.dirname(os.path.abspath(__file__)), "aeo-check.py"))
                m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
                sys.argv = ["aeo-check", u]
                with contextlib.redirect_stdout(io.StringIO()): r["aeo"] = m.main()
            except Exception as e: r["aeo"] = {"error": str(e)[:150]}
        res.append(r); print("OK ", u)
    os.makedirs(os.path.dirname(os.path.abspath(a.out)), exist_ok=True)
    json.dump({"generated": time.strftime("%Y-%m-%d %H:%M"), "results": res}, open(a.out + ".json", "w"), indent=2)
    L = ["# Teardown output (auto)", "", "| Metric | " + " | ".join(urllib.parse.urlparse(r['input']).netloc for r in res) + " |",
         "|---|" + "---|" * len(res)]
    def row(name, fn): L.append(f"| {name} | " + " | ".join(str(fn(r)) if not r.get("skipped") and not r.get("error") else "n/a" for r in res) + " |")
    row("Title", lambda r: r["title"][:70]); row("Title length", lambda r: r["title_len"])
    row("Meta description length", lambda r: len(r["meta_description"]))
    row("H1", lambda r: "; ".join(r["h1"])[:70]); row("H2 count", lambda r: len(r["h2"]))
    row("Words (home)", lambda r: r["word_count"]); row("Schema types", lambda r: ", ".join(r["schema_types"]) or "none")
    row("FAQ (schema Qs / heading)", lambda r: f'{r["faq_schema_questions"]} / {r["faq_in_headings"]}')
    row("Internal / external links", lambda r: f'{r["internal_links"]} / {r["external_links"]}')
    row("tel: links / forms", lambda r: f'{r["tel_links"]} / {r["forms"]}')
    row("Images missing alt", lambda r: f'{r["images_missing_alt"]}/{r["images"]}')
    row("Trust signals", lambda r: ", ".join(r["trust_hits"]) or "none"); row("CTA phrases", lambda r: ", ".join(r["cta_hits"]) or "none")
    row("Sitemap URLs", lambda r: r.get("sitemap", {}).get("url_count", "n/a"))
    row("Sitemap newest lastmod / updated in 30d", lambda r: f'{r.get("sitemap", {}).get("lastmod_newest")} / {r.get("sitemap", {}).get("lastmod_30d")}')
    row("Sitemap silos (top)", lambda r: ", ".join(f"{k}:{v}" for k, v in list(r.get("sitemap", {}).get("silos", {}).items())[:4]))
    row("Page patterns svc/loc/blog", lambda r: "/".join(str(r.get("sitemap", {}).get("pattern_counts", {}).get(k, 0)) for k in ("service", "location", "blog")))
    if a.psi:
        row("PSI mobile score", lambda r: r.get("pagespeed", {}).get("perf_score", r.get("pagespeed", {}).get("error")))
        row("Lab LCP s / CLS / TBT ms", lambda r: f'{r.get("pagespeed", {}).get("lab_lcp_s")} / {r.get("pagespeed", {}).get("lab_cls")} / {r.get("pagespeed", {}).get("lab_tbt_ms")}')
        row("Field LCP ms / INP ms (CrUX)", lambda r: f'{r.get("pagespeed", {}).get("field_lcp_ms")} / {r.get("pagespeed", {}).get("field_inp_ms")}')
    if a.aeo:
        L += ["", "## AEO pass (auto)", "", "| Metric | " + " | ".join(urllib.parse.urlparse(r['input']).netloc for r in res) + " |", "|---|" + "---|" * len(res)]
        row("AEO automated score /60", lambda r: r["aeo"].get("automated_score_of_60", r["aeo"].get("error")))
        row("Retrieval bots blocked", lambda r: ", ".join(b for b, v in r["aeo"]["robots"]["rules"].items() if v.startswith("BLOCKED")) or "none")
        row("Raw vs rendered words", lambda r: f'{r["aeo"]["js_visibility"]["raw_html_words"]} / {r["aeo"]["js_visibility"]["rendered_words"]}')
        row("Question H2/H3 / 25-80w answers", lambda r: f'{r["aeo"]["answer_structure"]["question_headings"]} / {r["aeo"]["answer_structure"]["answers_25_80_words"]}')
        row("Entity schema types", lambda r: ", ".join(r["aeo"]["schema"]["types"]) or "none"); row("sameAs links", lambda r: r["aeo"]["schema"]["sameAs_count"])
        row("llms.txt", lambda r: r["aeo"]["llms_txt"].get("status"))
        L.append("Manual AEO pass: ask each engine the fixed prompt set, log who is cited and why (see references/aeo-frontier.md section 9).")
    L += ["", "Not automated (do by hand, see SKILL.md Step 1/2): GBP category, rating, review count, photos; map-pack ranks; AI-engine citations; backlinks.",
          "Use for structure and patterns only. Never copy text, images, or branding."]
    open(a.out + ".md", "w").write("\n".join(L) + "\n")
    print("wrote", a.out + ".json", a.out + ".md")

if __name__ == "__main__":
    main()

```
