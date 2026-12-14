# START HERE: The AI UGC Studio

By HeyOz. A full AI UGC studio for ecom and D2C brands: 8 departments, 40 Claude skills, 6 AI creators. Casting to launch to testing, all inside Claude, rendered in HeyOz. Free to use and change (see LICENSE).

## The one rule
AI creators explain. AI creators demonstrate. They never say "I bought this". Real customers back the winners. Every skill follows it.

## 1. Fill in the Brand File (15 minutes)
Open `BRAND-FILE.md`, fill it in, keep it next to your skills. Every skill reads it first. Write "unknown" instead of guessing.

## 2. Install the skills (3 ways)
**A. Claude (claude.ai or the desktop app)**
1. Switch on code execution: Settings > Capabilities > "Code execution and file creation".
2. Go to Customize > Skills.
3. Click "+", then "Create skill", then "Upload a skill".
4. Upload one zip from `_upload-zips`. Each zip holds one skill folder.
5. Repeat for each skill you want, then switch them on.
Custom skills need a paid plan with code execution (Anthropic lists Pro, Max, Ultra, Team and Enterprise). On Team and Enterprise an owner may need to switch Skills on first.

**B. Claude Code**
Copy the skill folders you want into `~/.claude/skills/` (every project) or `.claude/skills/` inside one project. Keep each `SKILL.md` inside its folder. Type `/` plus the skill name, or just ask.

**C. No install**
Paste a `SKILL.md` into a chat or Project and say "Follow this skill".

## 3. Install these 10 first
1. Buyer Match
2. Cast Sheet
3. Hook Bank
4. UGC Script
5. Shot List
6. Scene Prompt
7. Captions
8. Claim Check
9. AI Label
10. Final QA

## 4. The 8 departments
- **Casting** (`01-casting`): Buyer Match, Creator Persona, Look + Setting, Voice Match, Cast Sheet
- **Writers Room** (`02-writers-room`): Hook Bank, UGC Script, Objection Script, Demo Script, Hook Swap
- **Set** (`03-set`): Shot List, Scene Prompt, Product Hold, B-roll Plan, Continuity
- **Edit Bay** (`04-edit-bay`): Rough Cut, Cut Every 2s, Captions, Safe Zones, Cutdowns
- **Sound** (`05-sound`): Voiceover, Pacing, Music Pick, Sound-off Test, Mix Notes
- **QA** (`06-qa`): Claim Check, AI Label, Rights Check, Brand Check, Final QA
- **Launch** (`07-launch`): Ad Copy, Names + UTMs, Spark Ads, Paused Build, Approve Gate
- **Lab** (`08-lab`): Hook Rate, Hold Rate, Winner Log, Remix Winner, Next Batch

## 5. What else is in here
- `cast/`: the 6 casting briefs, each with a HeyOz character prompt.
- `templates/`: script templates, the shot-list template (CSV for Sheets) and the 20-point QA checklist.
- `lab/weekly-lab-report.csv`: the Lab's weekly sheet. Import it into Google Sheets.
- `lab/lab-calculator.html`: open it in any browser to read one ad's hook rate, hold rate and cost per purchase.
- `SKILLS-INDEX.md`: all 40 skills in one table.

## 6. Make the ads in HeyOz
Video tab > UGC Video. Pick your creator in Avatar, your product in Product, paste the script, pick the Environment, Generate. Or connect HeyOz to Claude (Settings > Connectors > Add custom connector) and render from the chat.

## Rules that never change
- Nothing spends until a person approves it.
- No invented results, reviews or numbers.
- AI creators never pose as customers.
- Label AI content wherever the platform asks.
