---
name: karpathy-how-i-use-llms
description: >-
  Use when choosing which LLM app, model, tier, tool or mode fits a task (search
  vs thinking vs deep research, document-in-context, repo coding, dictation,
  memory, few-shot custom GPTs), or setting up a personal LLM workflow, based on
  Karpathy's 'How I use LLMs'.
---
# How I Use LLMs (Karpathy)

Use the actual product in front of you, on purpose. Pick the app, the model, and the tool for the job. Put the document in the context window instead of quizzing the model's memory. Try a fast model first, then a thinking model only when the problem is hard. Treat web reports as a first draft and follow the citations.

Source: Andrej Karpathy, *How I use LLMs*, 27 Feb 2025, official video [YouTube, 2:11:12](https://www.youtube.com/watch?v=EWvNQjAaOHw). Practical follow-up to *Deep Dive into LLMs like ChatGPT*. Official chapters, links, and the Excalidraw board are in the YouTube description.

This skill was drafted from that lecture after the X post [by @solenlive, 25 Nov 2026](https://x.com/solenlive/status/2125678195789926746) recirculated a watermarked, shortened reupload and quoted a different article about agent graphs. The post's claim that Karpathy said "Prompting is going away. Delete everything, keep Graph," and that the video teaches how to build agent graphs, is false. See **Claims versus what the video actually shows**.

This skill is the public lecture, written as a reusable playbook. Anything added beyond the lecture is marked **Addition**.

## Goal

After this is wired into how you work:

- You know which app and which model you are talking to, and you do not accidentally use a cheaper, dumber default.
- Fresh or niche facts go through a search tool, and you open the citations.
- Hard math or code gets a thinking / reasoning model only after a fast model has already been tried (or clearly failed).
- Long reports use deep research as a first draft, not as truth.
- Books, papers, and PDFs are loaded into the context window; you do not ask the model to "remember" a chapter it was not given.
- Real software work happens in a repo-aware editor (Cursor or equivalent), not by pasting snippets in a chat box.
- Repeated prompts become a saved, few-shot custom GPT (or equivalent), not a paste you rewrite each time.
- Memory and custom instructions hold preferences, not one-off tasks.

## When to use

- You are about to open ChatGPT, Claude, Gemini, Grok, or Perplexity and are not sure which model, tool, or mode to pick.
- A question depends on something recent, changing, or obscure (release dates, product offerings, news, stock moves).
- A bug, proof, or hard coding problem just got a shallow or wrong answer from a fast model.
- You are reading a paper, a book chapter, a lab result, or a screenshot and want the model to work from the text, not from training memory.
- You keep pasting the same instructions (translation, flashcards, a house style).
- You saw a social post that attaches this lecture to "graphs" or to Hanako's loops-and-graphs article. Use this skill for the lecture; use `agent-loops-and-graphs` for that article. They are not the same method.

## Inputs

- One real task you would do today (a question, a document, a coding change, a repeated prompt).
- The apps you already pay for, and which model each one is actually set to.
- Optional: the file, URL, screenshot, or repo the task is about.
- Optional: a current pricing page, because the dollar figures in the lecture are from February 2025.

## The model is a zip file

Keep this cartoon in mind. It is the lecture's main mental model, and every later choice follows from it.

- A new chat starts with an empty **context window** (working memory). You and the model take turns writing tokens into that stream until the chat ends. A new chat wipes it.
- The model itself is a lossy, probabilistic "zip file" of pre-training (internet-scale documents, months and tens of millions of dollars, done rarely) plus cheaper post-training (SFT and RL on conversations). Knowledge in the weights is hazy and **out of date**. That is the knowledge cutoff.
- Anything the model must be precise about right now — a paper, a chapter, a web page, a spreadsheet — has to be **inserted into the context window** (paste, upload, or a tool that fetches it). Do not ask the zip file to recall the exact chapter.
- Tools work the same way: the model emits a special "use this tool" token, the app runs the tool, and the result is written back into the context window as more tokens.

## Procedure

Do not watch the whole lecture before doing any work. Walk a single real task through this order. The lecture's own close is the same checklist.

### 1. See which model you are actually using

Free tiers often hide or swap the model. In the lecture, logged-out ChatGPT did not say which model was answering; the free tier was mostly GPT-4o mini, with limited access to the flagship. Plus was $20/month with a cap (then 80 GPT-4o messages every 3 hours). Pro was $200/month, unlimited flagship, and the only way to get o1 Pro and ChatGPT Deep Research.

**Prices, model names, and caps are as of February 2025.** Check the live pricing page and the model picker before you spend. The durable rule is: bigger models cost more, write better, know more, and hallucinate less; pay up only if you use them professionally and the cheaper tier is not enough.

The same rule applies on Claude, Gemini, and Grok. In the lecture he wanted Claude 3.5/3.7 Sonnet (not a weaker default), Gemini's paid Advanced models, and Grok 3 rather than Grok 2. He paid for several providers and called them his **LLM Council**: for a preference question (where to go on vacation) he asked all of them the same thing and compared answers.

Track models on public leaderboards if you need a snapshot. He pointed at Chatbot Arena (ELO) and Scale's SEAL leaderboard.

### 2. Try a fast model first; switch to thinking only when it is hard

Thinking / reasoning models are the ones further tuned with reinforcement learning. They spend tokens, and sometimes minutes, on an inner monologue: try ideas, backtrack, revisit assumptions. In Feb 2025, OpenAI's thinking models were the ones whose names started with "o" (o1, o3-mini, o1 Pro). Other labs were adding their own (Claude 3.7's extended thinking shipped while he was filming; DeepSeek R1 was easy to run via Perplexity).

They help on **hard math, code, and reasoning**. They are a waste of time on travel ideas or other soft questions.

Worked example from the lecture: a failed gradient check in an MLP. GPT-4o (flagship, no thinking) gave generic debug advice and missed the bug. o1 Pro thought for about a minute, on a $200/month plan, and found a parameter pack/unpack mismatch. Claude 3.5 Sonnet, Gemini, Grok 3, and DeepSeek R1 (via Perplexity) also found it. His habit: start with the fast model; if the answer looks thin, switch the same prompt to a thinking model. On Grok, turn on **Think**.

**Addition (2026):** thinking models are now common across labs and no longer unique to OpenAI. The habit is the same: fast first, then reason.

### 3. Use search for anything fresh, changing, or niche — and open the citations

If the answer is probably not in the zip file, do not guess. A search tool lets the model emit a query, visit pages, and dump their text into the context window.

Worked example: "When are new episodes of White Lotus season 3 getting released?" Without search, the model cannot know a schedule decided after its cutoff. With search, ChatGPT and Grok often triggered search on their own; Claude (in the lecture) admitted an April 2024 cutoff and could not answer; Gemini 2.0 Flash had search and citations, while Gemini 2.0 Pro Experimental did not.

He still defaulted to **Perplexity** for this class of query, out of habit, even after ChatGPT added a Search button. His test: if a normal Google search plus the top links would do it, use the search tool. Always click citations. Search can still hallucinate.

Search queries he actually ran:

```
When are new episodes of White Lotus season 3 getting released?
Is the market open today?
Where is White Lotus season 3 filmed?
Does Vercel offer a Postgres database?
What is Apple launching tomorrow, and what are some of the rumors?
Where is the Singles Inferno season 4 cast?
Why is Palantir stock going up? What is driving the enthusiasm?
When is Civilization 7 coming out exactly?
Has Bryan Johnson talked about the toothpaste he uses?
Is it safe to travel to Vietnam?
```

(Plus a "what is the gist of this thing I saw trending?" query, used to get context a single post does not have.)

If you already know the question is current, tick Search yourself rather than hoping the model notices.

### 4. Use deep research for a first-draft report, then read the sources

Deep research is search plus thinking, run for tens of minutes, over many pages and papers, into a long cited report. In the lecture, ChatGPT Deep Research was a Pro ($200/month) feature. Perplexity Deep Research and Grok Deep Search were the clones he also ran. He found ChatGPT's reports the most thorough, and the others shorter.

Worked example (supplements / Ca-AKG). He let it ask clarifying questions, then waited ~5–10 minutes. ChatGPT thought for 5 minutes, used 27 sources, and wrote up animal data, proposed mechanisms, safety, and references.

He also showed a **failure**: a table of US LLM labs missed xAI, included Hugging Face, and included a lab he did not consider major. The rule he states plainly: there are no guarantees. Any of it can be fabricated. Treat the report as a first draft and a reading list. Go into the papers.

Other deep-research jobs he actually ran: Brave vs Arc for privacy (he switched to Brave); life extension in mice; a landscape of US LLM labs.

### 5. Load the document; do not quiz the weights

Drag-and-drop a PDF, or paste a chapter, so the text is in the context window. Then start with a summary and ask questions as you read. He used this for an Arc Institute DNA language-model paper (Evo 2) and, constantly, for books.

For *The Wealth of Nations* (public domain on Project Gutenberg) he copied the chapter he was in, not the whole book, and primed the model with the setup below. He said it is rarely the case anymore that he reads a book alone, especially outside his field or in older language. The workflow in 2025 was still clunky (copy/paste between reader and chat). He wished for highlight-and-ask in the book itself.

PDFs may be converted to text and may drop or weakly read figures. A 30 MB paper once overflowed Claude's length limit in the lecture; he switched to ChatGPT.

### 6. Pick the code tool that matches the job

- **Python interpreter / ChatGPT Advanced Data Analysis:** let the model write and run code, then show plots. Example: OpenAI valuation over time with an exponential fit, including a 2030 extrapolation he treated as a toy, not a forecast.
- **Claude Artifacts:** inline apps, React prototypes, and diagrams (including Mermaid). This is the only place in the lecture the word "graph" appears: a Mermaid diagram of a *Wealth of Nations* chapter, not an agent-orchestration graph.
- **A repo-aware editor (he used Cursor, Composer / agent, Claude 3.7 Sonnet under the hood):** for professional code. Chat paste is too slow and has no repo context. He started a blank React app with a short brief, then iterated ("when either X or O wins I want confetti"). He called this style **vibe coding**: give the agent the goal, watch the files change, and fall back to reading the code when it is wrong. VS Code and Windsurf are named as the same class of tool.

### 7. Use the modality that is actually easier

- **Speech in, text out:** on the phone, use the transcribe-microphone (he estimated ~80% of mobile queries). On a Mac, ChatGPT had no equivalent mic button, so he used a system-wide transcriber, then **SuperWhisper** (also mentions Wispr Flow and MacWhisper), bound to F5. About half of desktop queries were spoken. He still types names of libraries and products that transcribe badly.
- **Speech out:** the app's Read Aloud is usually a bolted-on TTS model. **Advanced Voice Mode** is different: audio is handled more natively inside the model ("Omni"), can see the camera / video frames on the phone, and can talk in real time. He noted the backend likely samples still frames rather than true video.
- **NotebookLM:** drop documents in and generate an on-demand podcast (and ask questions of it).
- **Image in:** screenshots of nutrition labels, blood-test PDFs, ingredient lists, memes, baked-in subtitles. The transformer sees image patches as more tokens. OCR plus questions in one step.
- **Image out:** DALL-E and alternatives such as Ideogram, used for news visuals and thumbnails. Quality and taste vary; try more than one.
- **Video out:** a short survey of Sora, Veo 2, and peers; this section is a pointer, not a workflow.

Native ("Omni") multimodal is stronger than a tacked-on model that talks to the LLM only through text. Keep track of which one you are using. Features also differ between the web app and the phone app.

### 8. Save preferences and repeated prompts

- **Memory (ChatGPT, in the lecture, uniquely):** a small database of facts about you, prepended to later chats. Sometimes it writes a memory on its own; sometimes you have to ask. Manage, edit, and delete the list. He skipped showing his own because it was too personal. Use it for stable preferences (taste in movies), not for one-off tasks.
- **Custom instructions:** global style and identity. His examples: do not sound like an HR business partner; talk normally; be educational; default Korean to a chosen formality.
- **Custom GPTs:** a saved prompt you reuse, not a new kind of model. Put the instructions and a few worked examples in the GPT once; each use only changes the input. He builds these mostly for language learning. Few-shot examples beat a description with no examples. XML-like tags help when the examples are long.

## Prompt and packet templates

Shapes from the lecture. Fill the fields; typo-fixes in brackets are **Addition** (auto-captions were cleaned to the obvious intended wording).

### Search (fresh or niche fact)

```
When are new episodes of White Lotus season 3 getting released?
```

Tick Search (or use Perplexity) if you already know the cutoff will miss it. Then open the citations.

### Deep research (first draft of a report)

```
[Compound] is one of the health actives in [product] at [dose] per serving.
Research [compound]. Tell me why it might be found in [product],
its possible efficacy in humans or animal models, its potential
mechanism of action, and any potential concerns or toxicity.
```

Answer the model's clarifying questions (human vs animal, which sources, how long). When the report lands, pick the sources and read them.

### Document in context

```
Can you summarize this paper?
```

```
We are reading The Wealth of Nations.
Please summarize this chapter to start.
[paste the chapter, not the whole book]
```

Then read along and ask questions at the point you are stuck.

### Thinking-model retry

Give the **same** prompt and code to a thinking / reasoning model after the fast model missed it. Do not rewrite the problem into a softer question.

### Cursor / repo agent

```
Set up a new React repository, delete a lot of the boilerplate,
and please make a simple tic-tac-toe app.
```

Then iterate in the same agent: "When either X or O wins I want confetti."

### Memory and custom instructions

```
Can you please remember this?
```

```
Don't be like an HR business partner. Just talk to me normally.
Give me lots of explanations, education, and insights.
Be educational whenever you can.
```

Add only the standing defaults you always want (he added a default Korean formality).

### Custom GPT: few-shot task

Describe the task, then give 3–4 input/output examples. For long examples, wrap each one:

```
<example1>
<input>...</input>
<output>...</output>
</example1>
```

His three language-learning GPTs, as patterns you can copy to any repeated task:

1. **Extractor** — input a sentence; output vocabulary in a pasteable format (his: `Korean; English` for Anki).
2. **Detailed translator** — full-sentence translation first, then a part-by-part breakdown you can ask follow-up questions about. He preferred this to Google Translate / Naver / Papago for Korean.
3. **OCR + translate + break down** — "You will be given an image crop from a TV show [name] that shows a tiny piece of dialogue. First OCR it, then translate it, then break it down."

## Tool choices

All product picks below are what he used in February 2025 unless marked **Addition**. Recheck the current equivalent before you pay or switch.

- **Default chat:** ChatGPT ([chatgpt.com](https://chatgpt.com/)) as the most feature-rich incumbent. Not the only app.
- **Council / other chat apps:** [Claude](https://claude.ai/), [Gemini](https://gemini.google.com/), [Grok](https://grok.com/).
- **Search default (his habit):** [Perplexity](https://www.perplexity.ai/), or the Search toggle in ChatGPT / Grok.
- **Deep research:** ChatGPT Deep Research (then Pro-only); Perplexity Deep Research; Grok Deep Search.
- **Coding:** [Cursor](https://www.cursor.com/) Composer / agent, with a Claude model in the lecture. VS Code and Windsurf as the same category.
- **Diagrams and small web prototypes:** Claude Artifacts.
- **Plots and data:** ChatGPT Advanced Data Analysis (Python interpreter).
- **Documents-to-podcast:** [NotebookLM](https://notebooklm.google.com/).
- **Desktop dictation:** SuperWhisper (his pick); Wispr Flow; MacWhisper.
- **Tokenizer intuition:** [tiktokenizer.vercel.app](https://tiktokenizer.vercel.app/).
- **Leaderboards:** Chatbot Arena; Scale SEAL.
- **Board from the video:** [Excalidraw](https://excalidraw.com/); he published [the file he built up](https://drive.google.com/file/d/1DN3LU3MbKI00udxoS-W5ckCHq99V0Uqs/view?usp=sharing).
- **Image / video generation (surveyed, not a full workflow):** DALL-E, Ideogram, Sora, Veo 2.

**Addition (this user's stack):** Grok and Grok Bot already cover a lot of the chat / council role. Do not buy ChatGPT Pro, Cursor, or a dictation app just because they appear here. Reuse what you already pay for, and only add a tool when this playbook hits a wall (for example: you need repo-aware coding, or a saved few-shot GPT, or desktop dictation).

Do not pay a model to do a web search you could have toggled on. Do not pay a thinking model to answer a soft question. Do not use a chat box as your IDE when the work is in a repo.

## Quality checks

A run is actually following this lecture when all of the following hold:

- You can name the app, the model, and the pricing tier you used.
- Fresh or changing facts went through search (or deep research), and you opened at least one citation.
- A hard reasoning miss was retried on a thinking model, or you can say why thinking would not help.
- Any paper, chapter, or screenshot was in the context window, not "what do you know about this book?"
- Code that lives in a repo was edited in a repo-aware tool.
- A prompt you will reuse was saved with examples, not retyped.
- You treated long generated reports and tables as drafts. You can point to one claim you verified, or one the lecture itself showed can fail.

## Pitfalls

- Believing the solenlive (or copycat) caption. This lecture is not "delete everything, keep Graph," and it is not a course on agent graphs.
- Talking to a free or logged-out default and thinking you used the flagship model.
- Turning on thinking / Deep Research for a soft or already-known question, then waiting minutes for nothing extra.
- Accepting a search or deep-research answer without opening sources. He showed a missing-lab table on purpose.
- Asking the model about a chapter or PDF you never pasted.
- Pasting professional code into a web chat when the files are already on disk.
- Saving one-off chatter into Memory, or never reviewing the memory list.
- Writing a custom GPT with only a paragraph of instructions and no examples.
- Treating every "graph" in a recap of this video as an orchestration graph. The lecture's only graph is a Mermaid diagram.

## Claims versus what the video actually shows

Shown in the official lecture: a practical tour of LLM apps in February 2025; the zip-file / context-window cartoon; pricing-tier caution; the LLM Council; thinking models vs fast models; search and deep research, including a failed table; file upload and book-in-context reading; Python plots; Claude Artifacts (Mermaid); Cursor and vibe coding; audio / Advanced Voice / NotebookLM; image and video input and output; ChatGPT Memory, custom instructions, and few-shot custom GPTs; a closing checklist. He is explicit about knowledge cutoffs, hidden model routers, hallucinations, and uneven tool wiring across apps.

Not shown: any method for building agent graphs, loops, splitters, gates, or learning edges. He never says "Prompting is going away." He never says "Delete everything, keep Graph."

The only "graph" hit in the full official captions is at 1:12:37, where Claude Artifacts uses "the mermaid library to basically create or define a graph" of a book chapter.

The X post of 25 Nov 2026 (America/Chicago) by [@solenlive](https://x.com/solenlive) attaches a 2:04:12 reupload of this lecture, with an "ANTHROPIC" watermark, quotes Hanako's loops-and-graphs article, and claims Karpathy spent 124 minutes teaching graphs. Replies on that post already called the quote a lie. Local transcription of the X audio matches the official lecture, not the caption. The X file starts about six minutes into the official video (the ecosystem intro is cut) and is seven minutes shorter overall. The same fake quote has been attached to other Karpathy uploads of different lengths across X, LinkedIn, and YouTube.

The official video is free. Karpathy's description allows educational and internal training use, and forbids commercial resale, redistribution, external commercial use, and modifying the content to misrepresent its intent. This skill does not replace the lecture; it is a checklist so you can start today without sitting through two hours first. Watch the official YouTube copy, not the watermarked reupload.

Lecture-dated details that will go stale (and already have, in part): ChatGPT Plus/Pro prices and caps; o1 / o3-mini / GPT-4o names; Claude 3.5/3.7 and "Anthropic has no thinking model" (he already softened this mid-video when 3.7 shipped); Claude and Gemini search availability; "only ChatGPT has Memory"; Grok 3 vs later Grok models. Use the procedure, not the SKUs.

## Start today (under 2 hours)

Do not watch the full lecture first. Take one task you already have and leave with a named model, a chosen tool, and one saved habit.

1. **Minutes 0–15 — Pick the task and name the model.** Write one sentence: the job, and which app you will open. Open the model picker and the pricing / plan page. Write down the exact model name and whether Search, Think, or Deep Research is available on your plan. If you cannot name the model, fix that before prompting.
2. **Minutes 15–40 — Run the decision once.**
   - Current or niche fact: Search on two apps (for example Perplexity and whatever you already use). Open the citations.
   - Hard bug or proof: same prompt to a fast model, then to a thinking model. Keep a one-line note of who got it right.
   - Soft preference (travel, tools, taste): ask your LLM Council the same question, at least two apps.
   - A paper or chapter: paste or upload it, start with "summarize this," then ask one real question from the part you are reading.
3. **Minutes 40–70 — Use the right surface for code or data, if the task needs it.** A plot or table: Advanced Data Analysis or the equivalent code-runner. A throwaway UI or diagram: Artifacts. A change in a real repo: Cursor or your existing repo-aware agent, with a short brief, not a chat-box paste.
4. **Minutes 70–100 — Save one repeated prompt.** Turn a task you do more than twice (a translator, an extractor, a house style, a screenshot pipeline) into a custom GPT, a Claude Project, or a pasted instruction file, with 3–4 examples. Run it once on a new input.
5. **Minutes 100–120 — One preference, one memory.** Write a short custom instruction in your own voice (clear, not corporate). If the app has Memory, store one standing preference, then open the memory list and delete anything you would not want prepended forever. Optional: try desktop dictation for one query.

Done today means: you can name the model you used, you picked search or thinking or files on purpose, and one habit is saved for the next run. Watching the official lecture, or adding more council apps, can wait.

## Relation to agent-loops-and-graphs

**Keep these skills separate.** They do not teach the same thing.

`agent-loops-and-graphs` is Hanako's method for orchestrating multi-step agents: write a fail-able check first, split work into isolated units, merge in code, gate on blast radius, return one unit, and learn a constraint. That is the article the solenlive post quoted.

This skill is how a person (or a single worker) uses LLM *products* well: model and tier, tools, context, modalities, and reusable prompts.

They chain, they do not merge. Use this skill inside a Hanako **worker** or at the human gate (how that node talks to ChatGPT / Claude / Grok / Cursor). Use `agent-loops-and-graphs` when the problem is the shape of a multi-step system, not the chat settings. Do not take the solenlive caption as a reason to fold them together.

## Additions index

Everything marked **Addition** above is implementation help or a 2026 currency note, not from the lecture: typo-cleaned prompt wording, the note that thinking models are now widely available, the suggestion to reuse this user's existing Grok / Grok Bot stack before buying new plans, and the explicit cross-link to `agent-loops-and-graphs`. The zip-file cartoon, council habit, fast-then-think order, search / deep-research examples, book-in-context ritual, Cursor/vibe-coding demo, dictation setup, memory / instructions / few-shot GPTs, and the "treat reports as drafts" warning are from the source.
