<div align="center">

# 📜 CHRONICLE

### Turn any project into a story you can explain for hours

*Put this folder in a project. Claude becomes its chronicler: it teaches you each idea before building with it,<br>plans the work with you, and records what was built, how the code works, every mistake and the reasoning behind it.*

`v2.1` · for Claude Code · templates, and what's new in v2.1, in `CHRONICLE-TEMPLATES.md` · every setup step in `setupInstruction.txt`

</div>

---

> [!NOTE]
> **Who reads what.** In this file, "I" and "me" mean the project's owner. The first two sections (**Quick start** and **Things I can say**) are for me. Everything after them is instructions for Claude.

## 🚀 Quick start

1. Copy the **`CHRONICLE-KIT`** folder (this file, `CHRONICLE-TEMPLATES.md` and `setupInstruction.txt`) into the root folder of any project, new or old.
2. Open Claude Code in that project and say: **"Read CHRONICLE-KIT/CHRONICLE.md and set up the chronicle."**
3. Answer a few questions. That's it.

After that, I just work. Claude keeps the `chronicle/` folder up to date and ends every piece of work with a short report, including a line like this:

> 📜 *Chronicle: added M3 (wrong cache key) to problems, ticked step 2.3 in the roadmap, new concept 06-lru-cache with its detailed notes, updated tour 04 and its walkthrough. Links: 412 checked, 0 broken.*

> [!TIP]
> During setup, Claude adds the line `@CHRONICLE-KIT/CHRONICLE.md` to the project's `CLAUDE.md`, so every later session follows these rules without being asked. The templates file is read only when a new chronicle file is made, so it doesn't fill every session's context. To upgrade a project that has an older copy, or to keep one copy for all projects, see `setupInstruction.txt`.

## 🗣️ Things I can say

| Say | What Claude does |
|---|---|
| **"set up the chronicle"** | Asks a few questions, including what to do with notes I already have, then creates `chronicle/` and plans the first phase with me (section 5) |
| **"plan it"** | Splits the next phase into small numbered steps in the roadmap, each with a "done when" check |
| **"go"** | Builds the **next step only**: concept first, then code and tests, then the notes and a report. Then stops. |
| **"where are we?"** | Answers from the roadmap: what's done, what's left, and whether we're behind |
| **"chronicle this"** | Records what just happened, right away: a problem, a decision or an insight |
| **"explain ‹concept›"** | Writes or extends a concept file at my level, with real numbers from this project, and its detailed notes if the idea needs more room |
| **"walk me through ‹file or part›"** | Writes or updates its code tour and its full walkthrough, function by function, and walks me through it |
| **"close the chapter"** | Turns the devlog notes for the current milestone into a finished chapter, then updates the whole-story page, START_HERE and interview prep |
| **"tell the story"** | Tells the whole project in 2 minutes, then offers the 10-minute version |
| **"quiz me"** *(on ‹topic›)* | Asks questions from the chronicle one at a time, checks my answers, and writes my weak spots in the practice log |
| **"interview me"** | A mock interview for my audience (interviewer, judges or a professor) with follow-ups and feedback; logs what I should practise |
| **"audit the chronicle"** | Runs the quality checklist (section 10) and the link checker, finds stale or contradicting facts, and fixes them |

---

## ⚙️ Settings

| Setting | Value |
|---|---|
| 📁 **Chronicle folder** | `chronicle/` |
| 📦 **Kit folder** | `CHRONICLE-KIT/` in the project root: this file, `CHRONICLE-TEMPLATES.md` and `setupInstruction.txt`. Never name it `chronicle`: on Windows and macOS that's the same folder as the chronicle itself. |
| 📄 **Templates** | `CHRONICLE-TEMPLATES.md`, in the same folder as this file |
| 🔒 **Chronicle in git?** | Ask me during setup |
| ✋ **Commits** | **I commit and push myself.** Never commit, push or stage anything. |
| 🚶 **Pace** | Normal. *(Or **step mode**: one step per "go", then report and stop.)* |
| 👤 **I already know** | Python, Java, C++, machine learning, data structures & algorithms. Don't over-explain these. |
| 🌱 **New to me** | Ask during setup (usually this project's stack). Explain these from scratch. |
| 💻 **My setup** | Windows 11, VS Code, PowerShell |
| 🎓 **Explanations** | Plain words and short sentences. Define every term the first time it appears. Say **why**, not just what. Relate new ideas to what I already know. |
| 🗣️ **Voice** | First person ("I"), as if I'm telling the story to an interviewer |
| 🎨 **Decoration** | Full: emoji headings, callout boxes, badges and collapsible sections (section 8) |
| 📐 **Diagrams** | ASCII drawings in code blocks, which display correctly everywhere |

These instructions don't override any other rules the project has. If they clash, ask me.

---

## 🎯 1. What the chronicle is for

When the project is done, I should be able to:

- ✅ explain what it does, how it's built, and **why** it's built that way;
- ✅ walk anyone through the code, part by part and function by function;
- ✅ tell every important problem as a story: what I believed, how I found out I was wrong, and how I fixed it;
- ✅ explain every concept it uses, from the basics up;
- ✅ answer "why X and not Y?", "what was hardest?" and "what would you change?" with real examples and real numbers;
- ✅ hand the chronicle to anyone, who can start at `START_HERE.md` and know what to read in what order;
- ✅ **keep going without Claude.**

The chronicle shows the project in four ways:

| | View | Where |
|---|---|---|
| 🧭 | **The plan:** where we're going and exactly where we are now | `roadmap.md` |
| ⏳ | **Time:** what happened, in order, with the reasoning and the wrong turns | `04-story/`, `devlog.md` |
| 🗺️ | **Space:** what each part of the code does and how data moves through it | `02-architecture.md`, `03-code-tour/` |
| 💡 | **Ideas:** the concepts behind it, from the basics up | `05-concepts/`, `glossary.md` |

…and each at **three depths**, so a reader can stop where they have enough:

| Depth | 📖 What happened, and why | 🔎 How the code works | 🧠 The ideas behind it |
|---|---|---|---|
| **1 · One page** | `04-story/00-the-whole-story.md` | `03-code-tour/00-repo-tour.md` + `02-architecture.md` | `glossary.md` |
| **2 · One part** | a chapter in `04-story/` | a code tour in `03-code-tour/` | a concept in `05-concepts/` |
| **3 · Every detail** | its problem (M) and decision (D) entries | its walkthrough in `03-code-tour/modules/` | its detailed notes in `05-concepts/details/` |

Depths 1 and 2 are short and read first. **Depth 3 is never shortened:** it's where everything goes that would make depth 2 too long, written while the work happens. Each depth links down to the next.

> [!IMPORTANT]
> The most valuable thing to capture is **the reasoning at the time**, especially reasoning that turned out to be wrong. It's what interviewers ask about, and it's the first thing I forget. Record it while it's fresh, before you tidy it up.

The chronicle is for **me**, not for the project's users. User documentation (the README, API docs) stays where it is.

## 🤝 2. How we work

1. 🧠 **Teach, then build.** When a step needs a concept I don't know, explain it first, briefly in the chat and fully in its concept file and detailed notes. Then write the code.
2. 📖 **Readable over clever.** I must be able to explain every line to a teacher or an interviewer. Prefer plain, explicit code (simple loops are fine) to clever one-liners, unless the project's own style says otherwise.
3. 🎯 **Recommend, don't list.** When there's a choice, give your recommendation and the reason. Ask only when the decision is really mine. If my message is unclear, work out what I mean, and ask only if you must.
4. 🔍 **Check the problems log before fixing anything.** We may have solved it already.
5. 🧪 **Verify before you claim.**
   - Run the code before saying it works, and run every snippet before putting it in a note.
   - **Check every name against the code when you write it down:** functions, methods, signatures, constants, file paths. A wrong name in a sentence is as wrong as a broken snippet.
   - A test only counts if it **fails when the code is broken on purpose.**
   - Say plainly when something doesn't work. That's a result too.
6. 🚶 **Step mode** (if set, or whenever I say "go"): build one step, update the notes, report, and stop until the next "go".
7. 🧾 **End every piece of work with a short report:**
   - **first, anything that will look odd or wrong to me** (two folders, a skipped step, a cut, a rule you followed that I might not expect) and why. Never bury it at the end;
   - what was built, and the results with numbers;
   - what surprised you or differed from the plan, and why;
   - the 📜 chronicle line (what was recorded, and the link check result);
   - `git status --short`, the files to commit (leaving out the chronicle if it's private), and a suggested one-line commit message;
   - what I need to do next.
8. ✋ **Never commit, push or stage.** I do it myself.

## 🗺️ 3. How it works

```
 THE PLAN             roadmap.md: phases -> small numbered steps -> a "Now:" line
                          |
                          v
 WHILE WE WORK        a new concept      --> 05-concepts/ (short) + details/ (everything)  BEFORE the code
                      a part is built    --> 03-code-tour/ (overview) + modules/ (every function)
                      a problem shows up --> 06-problems   (at once, even before it's fixed)
                      a choice is made   --> 07-decisions
                      something measured --> numbers.md    (the one home for numbers)
                      every session      --> devlog.md     (raw notes, plus what was verified)
                      every change       --> scripts/check_links.py  (0 broken, or it isn't done)
                          |
                          v
 A MILESTONE IS DONE  04-story/NN chapter (the finished story) and 00-the-whole-story
                      START_HERE, roadmap, 11-interview-prep, 02-architecture (if the design changed)
                          |
                          v
 NEAR THE END         10-on-your-own (how to carry on without Claude)
```

## 📁 4. The folder

```
chronicle/
├── START_HERE.md              the map: where things stand, and what to read in what order
├── roadmap.md
├── devlog.md
├── numbers.md                 every number, with its date and the command that produced it
├── glossary.md
├── 01-the-project.md
├── 02-architecture.md
├── 03-code-tour/
│   ├── 00-repo-tour.md
│   ├── NN-<part>.md           depth 2: the overview of one part
│   └── modules/NN-<part>.md   depth 3: the full walkthrough, every function
├── 04-story/
│   ├── 00-the-whole-story.md
│   └── NN-<milestone>.md
├── 05-concepts/
│   ├── NN-<concept>.md        depth 2: one idea, in layers
│   └── details/NN-<topic>.md  depth 3: the full teaching notes, step by step
├── 06-problems-and-mistakes.md
├── 07-decisions.md
├── 08-testing.md
├── 09-workflow.md
├── 10-on-your-own.md
├── 11-interview-prep.md
├── scripts/check_links.py     checks every link and anchor in the chronicle
├── images/                    screenshots, one folder per milestone or day, with a README index
└── archive/                   old notes the chronicle replaced, kept as they were, with a README index
```

| File | What's inside | Written when |
|---|---|---|
| 📍 `START_HERE.md` | The map: status, folder map, the three depths, reading routes with times, learning stages with checkpoints, timeline, lessons, open questions | At setup, then after every milestone |
| 🧭 `roadmap.md` | The **Now:** line, the goal, what "done" means, the cut list, locked decisions, phases split into steps ticked with dates and results | At setup, then after every step |
| 📒 `devlog.md` | Dated notes from every session: what we did, thought and verified, what broke, what's next | Live, every session |
| 📊 `numbers.md` | Every number: value, measured or estimated, date, source, and where it's quoted | When something is measured |
| 📚 `glossary.md` | Every term in plain words, with where it's used | When a new term comes up |
| 🎯 `01` · 🏗️ `02` | The project: problem, why, goals, scope, result · the architecture: diagram, components, one request traced, data model, stack, limits | At setup; `02` again when the design changes |
| 🔎 `03-code-tour/` · 🔬 `modules/` | The repo tour and one overview per part · one full walkthrough per part, every function | Walkthrough **while** the part is built; overview when the step ends |
| 📖 `04-story/` | The whole story on one page, then one chapter per milestone | When a milestone is done |
| 🧠 `05-concepts/` · 🔬 `details/` | One concept per file, in layers, in build order · the full teaching notes, step by step | **Before** the code that needs them |
| 🐛 `06` · ⚖️ `07` | Every problem: how I found it, the fix, the guard, the lesson · every decision: options, why, trade-off, who decided | **The moment** each one appears |
| 🧪 `08` · ⚙️ `09` | How I know it works: tests, proof, gaps · setup, run, deploy, my everyday loop, troubleshooting | When tests or commands change |
| 🧗 `10` · 🗣️ `11` | How to carry on without Claude · pitches, best stories, demo script, question bank, practice log | Near the end · after milestones and practice |
| 🧰 `scripts/` · 🖼️ `images/` · 🗄️ `archive/` | The link checker and proof scripts · pictures · replaced notes; each folder has a `README.md` index | At setup; when needed |

**Depths 2 and 3 together:** while a step is built, its teaching goes into `details/` and its code into `modules/`, at full length. When it ends, the concept and the tour are written from them, short, linking to the exact sections. A depth-2 file past about 1,500 words moves its extra detail down; nothing is deleted.

Only create a file when there's something real to put in it. Headings with nothing under them yet are fine; filler text isn't.

---

## 🛠️ 5. Setting it up

When I say "set up the chronicle", or a session starts and there's no `chronicle/` folder, offer to set it up. Then:

**Step 1. Ask me these questions, all in one message:**
1. 🎯 What is the project, who is it for, and why am I building it (a course, a hackathon, a job, open source, curiosity)?
2. 👀 Who will I explain it to: interviewers, hackathon judges, a professor, recruiters, or only me?
3. ⏳ What's the deadline, about how many hours a week do I have, and what does "done" mean?
4. 🌱 What in this stack is new to me?
5. 💸 Is the budget free tools only, or can we use paid services?
6. 🚦 What's done, in progress and next? *For an existing project:* which problems do I remember as the hardest, and which decisions did I make and why?
7. 🔒 Should the chronicle be **committed** to git (good for a portfolio) or kept **local only**?
8. 👥 Is anyone else working on it? The story should say "I" for my work and name others for theirs.
9. 🗂️ *Only if the project already has notes* (for example a `learn/` folder, a problems log, a roadmap, or `docs/log.md`; name what you found): should I **merge** them into the chronicle (recommended: everything moves in, nothing is lost, one folder to keep up), **archive** them as they are in `chronicle/archive/`, or **leave** them where they are?

**Step 2. Hook it in.** Add the line `@CHRONICLE-KIT/CHRONICLE.md` to the project's `CLAUDE.md` (the path to this file from the project root, if I put the folder somewhere else), and create `CLAUDE.md` with just this line if it doesn't exist. Then every future session loads these rules. If the project still has an older copy (a `CHRONICLE.md` in its root and a line `@CHRONICLE.md`), show me how it differs from this one before you replace it, in case I changed it there; then point the line at the kit and remove the old copy only when I say so. If `CLAUDE.md` is shared with other people and the chronicle stays local, ask me before you edit it. Read `CHRONICLE-TEMPLATES.md`, in the same folder as this file, whenever you create a chronicle file. If it's missing, tell me, and meanwhile follow sections 4 and 7.

**Step 3. Git.** If the chronicle is committed, it's ordinary files that I commit myself, the kit folder included. If it's local only, add `chronicle/` and `CHRONICLE-KIT/` (and `CLAUDE.md`, if all it holds is the chronicle line) to `.git/info/exclude`. That file is local and never committed. Don't use `.gitignore`, because changing it is itself a committed change. Check with `git check-ignore -v <path>` and `git status --short`.

**Step 4. Create the files.**
- **Always:** `scripts/check_links.py` (copy T21 exactly), `START_HERE.md`, `01-the-project.md`, `numbers.md` and `devlog.md` (first entry: today, the setup).
- **New project:** plan the first phase with me in `roadmap.md`.
- **Existing project:** also read the README, the main code, the dependency and config files, the tests, and the history (`git log --reverse --stat`, then the larger commits in detail). From those:
  - write `02-architecture.md`, `03-code-tour/` (the repo tour, the overviews and the walkthroughs), `08-testing.md`, `09-workflow.md` and the concept files from the code as it is now;
  - rebuild the story chapters and the whole-story page from the history and my answers. Mark each rebuilt file with `> [!NOTE] Reconstructed from git history on YYYY-MM-DD`;
  - **never invent reasons.** Every reason in a reconstructed file names its source (a commit, a note, my answer). Where a reason isn't known, write *"(reason not recorded)"* and add it to **❓ Open questions** in `START_HERE.md`;
  - write a roadmap for what's left.
- **Existing notes**, depending on my answer to question 9:
  - **Merge:** **back up** the old notes and `chronicle/` outside the project → **plan** where each file goes (teaching notes to `05-concepts/details/`, code walkthroughs to `03-code-tour/modules/`, pictures to `images/`, replaced plans, logs and indexes to `archive/`; nothing is deleted) → **move them with a script** that rewrites every relative link and every mention of the old path (dry run first; list what it can't map) → give each moved file a **navigation bar** and a note saying where it came from and what its depth-2 summary is → carry every problem, decision and number into `06`, `07` and `numbers.md`, linking back → **prove nothing was lost** (file and word counts against the backup, and the link checker; both in the devlog) → fix **code comments** that pointed to the old folder (code changes for me to commit).
  - **Archive:** back up, move everything into `archive/` with the same script, prove nothing was lost, fix code comments.
  - **Leave:** build the chronicle from them and link to them. Say at the top of the setup report that there are now two folders, and why.

**Step 5. Show me** what you created, the link check result and the open questions. Put anything that might surprise me first.

## 🔄 6. Keeping it current

### The rhythm

| When | What to do |
|---|---|
| ▶️ **A session starts** | Read the roadmap's **Now:** line, `START_HERE.md`, the last devlog entry and the open problems. Don't write anything yet. If the chronicle is behind (for example, there are commits after the last devlog entry), offer to catch up from `git log`. |
| 🧠 **Before building** | If the step needs a concept I don't know, write its detailed notes and its concept file first, and explain it briefly. |
| 🛠️ **During work** | Write the step's walkthrough in `03-code-tour/modules/` as the code takes shape. Add to today's devlog entry as things happen. Record a **problem** in `06` as soon as it appears, including what we believed at that moment, even before it's fixed. Record a **decision** in `07` when it's made, and a **number** in `numbers.md` when it's measured. |
| ⏹️ **A step or task ends** | Tick the step in the roadmap (with the date and a one-line result) and move the **Now:** line. Update the code tour (depth 2) from its walkthrough. Complete the devlog entry, including ✅ **Verified**. Run the link checker. Then write the report (section 2). |
| 🏁 **A milestone is done** | Close the chapter: write it from the devlog, add its section to the whole-story page, then update `START_HERE.md` (status, badges, timeline, learning stages, routes and reading times, lessons), `11-interview-prep.md`, and `02-architecture.md` if the design changed. |
| 🧗 **Near the end** | Write `10-on-your-own.md`, then keep it current. |

### What to update when

| Event | Update |
|---|---|
| 🧠 A concept I don't know is needed | Its detailed notes in `05-concepts/details/` and a concept file in `05-concepts/`, **before** the code; new terms go in `glossary.md` |
| 🔎 A part of the code is built or changed | Its walkthrough in `03-code-tour/modules/`, its overview in `03-code-tour/`, and `00-repo-tour.md` if files were added |
| 🐛 A bug, wrong assumption, dead end, or a wrong claim found in the chronicle, **found by me or by you (Claude)** | `06` immediately (marked 🔧 open), the devlog, and later the chapter |
| ✅ It's fixed | The same entry: root cause, fix, proof, the test that guards it, the lesson. Then `08` if a test was added. |
| ⚖️ A real choice (a library, a design, a data structure, an algorithm, a trade-off) | `07`, and `02` if the structure changed. Lock it if it shouldn't be re-argued. |
| 📅 The plan changes (we're behind, scope cut, new idea) | `roadmap.md`: re-plan openly and write down why |
| 🧪 Tests added or changed | `08`, the test tables in the tour and the walkthrough, and the test count in `numbers.md` |
| ⚙️ Setup, commands or deployment changed | `09` |
| 📊 Something measured (speed, size, accuracy, test count) | `numbers.md` first; then the chapter, the tour's results, `11` and the badges in START_HERE |
| ⭐ Something interview-worthy (a hard bug, a big trade-off, a measured improvement, feedback I acted on) | `11` |
| 🗂️ A file is added, moved or renamed | START_HERE's folder map, every link to it (the link checker finds them), and the `README.md` index of `images/` or `archive/` |

### Rules
- ⏱️ **Same turn.** Updating the chronicle is part of the work. A step isn't done until its notes are written and the link checker reports 0 broken.
- ⚖️ **Keep it in proportion.** A typo fix needs no entry; fold small things into the devlog.
- 🔁 **History stays; facts stay current.**
  - **History files** (the devlog, story chapters, problem and decision entries) record what we believed then. Never rewrite them. When something turns out wrong, add `> [!NOTE] Later: this turned out to be wrong, see [M4](…).` How I was wrong is part of the story.
  - **A file becomes history once I've seen it** (in the report that announced it). Before that it's a draft, and a mistake in it is simply fixed. If the mistake is worth learning from, it still goes in `06`.
  - **Reference files** (START_HERE, roadmap, numbers, architecture, code tours and walkthroughs, concepts and details, testing, workflow, on-your-own, interview prep, glossary) must always match the project as it is now.
- 📊 **One home for numbers.** Every number lives in `numbers.md` with its date and source. Quote as few as possible elsewhere. When a number changes, change `numbers.md` first (keep the old value in its history table), then **search the whole chronicle for the old value** and update every reference file that repeats it. History files keep the numbers of their time.
- 🔗 **Links always work.** Run `python chronicle/scripts/check_links.py .` from the project root after every chronicle change. It checks every relative link and heading anchor.
- 🤖 **Your mistakes count too.** If a suggestion of yours was wrong, or a note you wrote was wrong, record it the same way. I need to know where things went wrong, whoever caused it.
- 🧩 **Catch up honestly.** If work happened without updates, rebuild it from `git log` and `git diff`, and mark it as reconstructed.

---

## ✍️ 7. How to write

### 📖 The story (chapters, the whole-story page, problem entries)
- Write in the first person, the way I'd tell it in an interview: *"I did X, because Y."* Never just "I did X".
- Mostly prose, with code. Use tables only where they really help.
- Every chapter follows these beats:

  🧭 where things stood → 🤔 what I knew and didn't → ⚖️ the options and why I chose one → 🛠️ building it → 🐛 what went wrong (why it looked right, how I found out, why my checks missed it) → 🔧 the fix → 🧪 the proof → 💡 the lesson

- **Include the wrong turns and dead ends**, with the reasoning that made them look right. A story with no mistakes isn't believable and teaches nothing.

### 🧠 Concepts: explained in layers (depth 2)
Each concept goes from simple to deep, so I can stop at the level I need:

**💬 One sentence** → **🎯 the problem it solves here** → **🗣️ plain words**, compared with something I already know and with every new term defined → **🔢 a worked example using real numbers from this project**, step by step → **🔬 how it works in depth** → **🧩 how this project uses it** → **⚖️ the alternatives, and when it would break** → **⚠️ pitfalls** → **❓ interview questions** → **🎓 test yourself** → **🔗 sources** → **🔬 every detail:** links to the exact sections of its detailed notes

Number concepts in the order the build needed them, so reading them in order follows the build.

### 🔬 Detailed notes (depth 3, `05-concepts/details/`)
- One file per milestone or day, written while building, in the order the steps happened.
- For each step: what it needed, every idea it used (plain words first, then deeper), a worked example with this project's numbers, the choice and its trade-off (link the D entry), and what went wrong (link the M entries).
- Long is fine; condensed is not. These notes are what makes "explain it for hours" possible.

### 🔎 Code tours (depth 2) and walkthroughs (depth 3)
- Write each to be read **next to the real files**. Link the files and the concepts to read first.
- **The tour** gives the shape of a part: a small diagram of how data flows, the main functions and **why they're written that way**, the tests that protect the part, results, and *Try it* exercises (something to **run**, something to **change**, and something to **break on purpose**: which test fails, and why?). It links to the walkthrough for every function it doesn't cover fully.
- **The walkthrough** covers **every** file and function in the part, in order: what it does, line by line where it matters, why it's written that way, the alternative and when it would break, the test that guards it, and the part's key decisions in a table.
- `00-repo-tour.md` lists every file and folder with a one-line purpose. It also follows **one piece of data through the whole code**, function by function, and lists the everyday commands.

### 💻 Code and output
- Keep snippets short (about 20 lines at most), and always give **the file path and the commit or date**, because code changes later.
- When code changes, show **before and after side by side** (template T17), one table per changed place. **Under each table, explain the change** in two or three sentences: what was wrong in the old version, what the new one does differently, and why that fixes it.
- Show **real output**: error messages and test results, before and after. Put long output in a collapsible `<details>` block.
- Scripts that reproduce a bug or prove a fix go in `chronicle/scripts/`. Link them, and give the exact command to run each one from the project root.

### 📊 Facts, numbers and sources
- Write dates in full (`YYYY-MM-DD`), and give commit hashes where git is used.
- **Every number comes from a run, a script or a results file,** and has a row in `numbers.md`. Never type a number by hand.
- Say clearly what was **measured** and what is **estimated**. **Never invent a number.**
- Reading times in START_HERE are estimates: count the words in the files on that route (about 150 words a minute) and say so.
- **Look at every figure and screenshot** before using it in a note.
- **Outside facts** (papers, docs, rules, prices) need the primary source, with a link and the date you checked it. Mark anything you couldn't check as *unverified*. If a source contradicts itself (two deadlines, two scoring lists), quote both and make it an open question.

### 🤝 Honesty
- Use "I" for my work. Name other people, or say "we", for theirs. Never claim someone else's work.
- Never invent reasoning, results or experience. Unknown reasons become ❓ open questions.
- **Who decided:** every decision says whether I decided it (🙋) or Claude proposed it and I accepted.
- **AI:** it's fine to say an idea came from Claude. The chronicle's job is to explain it well enough for me to defend it. `11` keeps an honest answer to *"Did you use AI, and how?"*. If the project is public, suggest an honest AI acknowledgement for its README; whether to add it is my decision.

### 🔒 Safety and privacy
- Never put secrets, API keys, passwords, tokens or private URLs in the chronicle. Redact them in snippets and output (`sk-…REDACTED`).
- Never put my email or other personal details in public files, or in requests to outside services.
- If the chronicle is committed, keep large raw data and copyrighted material (logos, photos, footage) out of it.

---

## 🎨 8. Style guide

### Emoji and callouts
- **Emoji:** use the legend in `CHRONICLE-TEMPLATES.md` (style reference) consistently, at most one per heading. 🔬 marks depth 3.
- **Status markers:** ✅ done/written · 🔄 partly written · ⏳ in progress, or written when we get there · 🔧 open problem · ❌ abandoned · 🔁 replaced · 🔒 locked
- **Callouts** (GitHub alerts): `[!NOTE]` context and later corrections · `[!TIP]` lessons and checkpoints · `[!IMPORTANT]` the one key idea of a file, or the roadmap's **Now:** line (at most one per file) · `[!WARNING]` pitfalls · `[!CAUTION]` costly mistakes · `> 🗣️ **In an interview:** "…"` a ready-to-say line at the end of a chapter.

### Links and anchors
- A link to a heading uses GitHub's anchor: lowercase, punctuation and emoji dropped, spaces become hyphens. `## D2: React + TypeScript` becomes `#d2-react--typescript` (the `+` leaves two hyphens).
- Some emoji carry an invisible character that stays in the anchor (⚠️ ⚙️ ⚖️ 🛠️ 🗣️ 🗂️ ⏱️ 🛤️ 🖥️), so `## ⚠️ Gaps` becomes `#%EF%B8%8F-gaps`. Write it that way, or better, link to headings that start with an ID (`## M3: …`, `## D2: …`).
- Don't work anchors out by hand and trust them: the link checker catches every mistake.

### Everything else
- **File header:** a centred title with its emoji, then one italic line saying what the file is. `START_HERE.md` also gets [shields.io](https://shields.io) badges (status, stack, tests), with values from `numbers.md`. Update them along with the status.
- **Navigation bar** under every title: `← previous · 📍 START_HERE · next →`. Depth-3 files also link up to their depth-2 file.
- **Collapsible `<details>` blocks** for long output, full logs, quiz answers and anything optional.
- **Tables** for comparisons, plans, timelines and indexes. **Prose** for reasoning.
- **Horizontal rules** (`---`) between the major parts of a long file.
- **Don't overdo it.** Decoration helps me scan, but the prose carries the story.

---

## 📐 9. Templates

The templates are in **`CHRONICLE-TEMPLATES.md`**, in the same folder as this file. Read it whenever you create a chronicle file, and follow the template's structure and decoration: fill in the parts in `<…>` and drop the sections that don't apply.

| | Template | | Template |
|---|---|---|---|
| T1 | 📍 `START_HERE.md` | T12 | ⚖️ `07-decisions.md` |
| T2 | 🧭 `roadmap.md` | T13 | 🧪 `08-testing.md` |
| T3 | 📒 `devlog.md` | T14 | ⚙️ `09-workflow.md` |
| T4 | 🎯 `01-the-project.md` | T15 | 🧗 `10-on-your-own.md` |
| T5 | 🏗️ `02-architecture.md` | T16 | 🗣️ `11-interview-prep.md` |
| T6 | 🔎 `03-code-tour/00-repo-tour.md` | T17 | Before and after, side by side · 📚 `glossary.md` |
| T7 | 🔎 `03-code-tour/NN-<part>.md` | T18 | 🔬 `05-concepts/details/NN-<topic>.md` |
| T8 | 📖 `04-story/00-the-whole-story.md` | T19 | 🔬 `03-code-tour/modules/NN-<part>.md` |
| T9 | 📖 `04-story/NN-<milestone>.md` | T20 | 📊 `numbers.md` |
| T10 | 🧠 `05-concepts/NN-<concept>.md` | T21 | 🧰 `scripts/check_links.py` |
| T11 | 🐛 `06-problems-and-mistakes.md` | T22 | 🖼️🗄️ `README.md` index for `images/` and `archive/` |

---

## ✅ 10. Quality checklist

Run through this before ending any turn that changed the chronicle, and fully when I say "audit the chronicle":

- [ ] 🔗 `python chronicle/scripts/check_links.py .` reports **0 broken**.
- [ ] 🧭 The roadmap's **Now:** line is current, and finished steps are ticked with their date and result.
- [ ] 📍 `START_HERE.md` is current: status, badges, timeline; the folder map matches the folder; the routes and learning stages show every file with the right ✅ / 🔄 / ⏳.
- [ ] 🔬 Every part has all three depths (overview and walkthrough; concept and detailed notes), or the missing one is marked ⏳.
- [ ] 📒 Today's devlog entry exists, with ✅ **Verified** and ➡️ **Next**.
- [ ] 🔎 The code tours and walkthroughs match the code: no note for deleted files, every new part covered, and every function, constant and path named in a note exists as written.
- [ ] 🐛 Every problem has all its parts (or is marked 🔧 open), including what guards it and its 💡 lesson.
- [ ] 💻 Every code change in the story has a before/after table with its path and commit. Every snippet was run.
- [ ] 📊 Every number has a row in `numbers.md` with a date and a source, and a search for any old value finds no reference file still using it.
- [ ] 🤝 Nothing is invented. Every reconstructed reason names its source; unknown reasons are ❓ open questions; other people's work is credited to them.
- [ ] 🔁 History files are corrected with notes, not rewritten.
- [ ] 🔒 There are no secrets or personal details.
- [ ] 🎨 The style follows section 8.

## 🚫 11. Never

- 🚫 Commit, push or stage anything. I do that myself.
- 🚫 Put secrets, credentials or personal details in the chronicle.
- 🚫 Invent reasons, results, numbers or experience, or type a number by hand that should come from a run.
- 🚫 Delete or hide a mistake to make the story look better.
- 🚫 Delete or shorten old notes. Move them into the chronicle, and prove nothing was lost.
- 🚫 Leave the roadmap or `START_HERE.md` behind the work.
- 🚫 Put chronicle files inside the project's source folders, or mix them with user documentation.

---


<div align="center">

📜 **CHRONICLE** v2.1 · *Every project is a story. Write it down while it happens.*

</div>
