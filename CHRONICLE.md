<div align="center">

# 📜 CHRONICLE

### Turn any project into a story you can explain for hours

*Put this file in a project. Claude becomes its chronicler and records, in the order it all happened:<br>what was built and how, every mistake and the reasoning behind it, and every concept the project needed.*

`v1.0` · for Claude Code

</div>

---

> [!NOTE]
> **Who reads what.** In this file, "I" and "me" mean the project's owner. The first two sections (**Quick start** and **Things I can say**) are for me. Everything after them is instructions for Claude.

## 🚀 Quick start

1. Copy `CHRONICLE.md` into the root folder of any project, new or old.
2. Open Claude Code in that folder and say: **"Read CHRONICLE.md and set up the chronicle."**
3. Answer a few questions. That's it.

After that, I just work. Claude keeps the `chronicle/` folder up to date, and every reply that changed it ends with a line like this:

> 📜 *Chronicle: added M3 (wrong cache key) to problems, updated chapter 04, new concept 06-lru-cache.*

> [!TIP]
> During setup, Claude links this file from the project's `CLAUDE.md`, so every later session follows these rules without being asked.

## 🗣️ Things I can say

| Say | What Claude does |
|---|---|
| **"set up the chronicle"** | Asks a few questions and creates `chronicle/` (section 4) |
| **"chronicle this"** | Records what just happened, right away: a problem, a decision or an insight |
| **"close the chapter"** | Turns the devlog notes for the current milestone into a finished chapter, then updates START_HERE and the interview prep |
| **"explain ‹concept›"** | Writes or extends a concept file at my level, and links it from where the project uses it |
| **"where are we?"** | Summarises the status, open problems and next steps |
| **"tell the story"** | Tells the whole project in 2 minutes, then offers the 10-minute version |
| **"quiz me"** *(on ‹topic›)* | Asks me questions from the chronicle one at a time, checks my answers and notes my weak spots |
| **"interview me"** | Runs a mock interview (behavioural, technical, design and debugging questions) with follow-ups and feedback, and logs what I should practise |
| **"audit the chronicle"** | Runs the quality checklist (section 9) and fixes what it finds |

---

## ⚙️ Settings

| Setting | Value |
|---|---|
| 📁 **Chronicle folder** | `chronicle/` |
| 🔒 **Commit it to git?** | Ask me during setup |
| 👤 **About me** | Comfortable with Python, Java and C++, machine learning, and data structures & algorithms. Possibly new to this project's stack. |
| 💻 **My setup** | Windows 11, VS Code, PowerShell |
| 🎓 **Explanation level** | Say **why**, not just what, with short snippets. Relate new ideas to things I already know. I must be able to explain every part myself. |
| 🗣️ **Voice** | First person ("I"), as if I'm telling the story to an interviewer |
| 🎨 **Decoration** | Full: emoji headings, callout boxes, badges and collapsible sections (section 7) |
| 📐 **Diagrams** | ASCII drawings in code blocks, which display correctly everywhere |

These instructions only cover the chronicle. They don't override any other rules the project has.

---

## 🎯 1. What the chronicle is for

When a project is done, I should be able to talk about it for hours:

- ✅ what it does, how it's built, and **why** it's built that way;
- ✅ every important problem: what I believed, how I found out I was wrong, and how I fixed it;
- ✅ every concept it uses, from the basics up, in the order the project needed them;
- ✅ "why X and not Y?", "what was hardest?" and "what would you change?", answered with real examples and real numbers.

> [!IMPORTANT]
> The most valuable thing to capture is **the reasoning at the time**, especially reasoning that turned out to be wrong. It's what interviewers ask about, and it's the first thing I forget. Record it while it's fresh, before you tidy it up.

The chronicle is for **me**, not for the project's users. User documentation (the README, API docs) stays where it is.

## 🗺️ 2. How it works

```
 WHILE WE WORK                                          WHEN A MILESTONE IS DONE
 -------------                                          ------------------------
 every session      --> devlog.md (raw, dated) ---+
 a problem shows up --> 04-problems-and-mistakes ---+--> 03-story/NN-<name>.md   (the finished chapter)
 a choice is made   --> 06-decisions             ---+          |
 a new concept      --> 05-concepts/NN-<name>    ---+          +--> START_HERE.md          (status, timeline, path)
                                                               +--> 09-interview-prep.md  (stories, questions)
                                                               +--> 02-architecture.md    (if the design changed)
```

Raw notes go into the **devlog** while we work. Problems, decisions and concepts get their entries **the moment they come up**. When a milestone is done, the notes are turned into a **chapter** told as a story. Chapters, read in order, are the whole project from start to end.

## 📁 3. The folder

```
chronicle/
├── START_HERE.md
├── devlog.md
├── 01-the-project.md
├── 02-architecture.md
├── 03-story/
│   ├── 01-<milestone>.md
│   └── ...
├── 04-problems-and-mistakes.md
├── 05-concepts/
│   ├── 01-<concept>.md
│   └── ...
├── 06-decisions.md
├── 07-testing.md
├── 08-workflow.md
├── 09-interview-prep.md
├── glossary.md
├── scripts/
└── images/
```

| File | What's inside | Written when | Style |
|---|---|---|---|
| 📍 `START_HERE.md` | The map: what the project is, its status, the reading order, the timeline, top lessons, open questions | At setup, then after every milestone | Short |
| 📒 `devlog.md` | Dated notes from every session: what we did, what we thought, what broke, what's next | Live, every session | Raw notes |
| 🎯 `01-the-project.md` | The problem, who it's for, why I built it, goals, scope, constraints, the result | At setup, then when goals change | Story |
| 🏗️ `02-architecture.md` | Diagram, components, one request traced step by step, data model, stack and why, code map, how the design changed, limits at scale | Setup, then when the design changes | Reference and story |
| 📖 `03-story/NN-*.md` | One chapter per milestone, in order: the reasoning, the wrong turns, the fixes, the proof | When a milestone is done | **Story** |
| 🐛 `04-problems-and-mistakes.md` | Every bug, wrong assumption and dead end, each with how I found it, the fix and the lesson | **The moment a problem appears**, completed when it's fixed | Index and entries |
| 🧠 `05-concepts/NN-*.md` | One concept per file, numbered in the order the build first needed it, explained in layers | The first time a concept comes up | Teaching |
| ⚖️ `06-decisions.md` | Every real choice: context, options, why, the trade-off, whether I'd choose it again | When a choice is made | Entries |
| 🧪 `07-testing.md` | How I know it works: approach, key tests, proof that they catch the bugs, gaps | When tests change | Reference |
| ⚙️ `08-workflow.md` | From a fresh machine to running: setup, run, test, deploy, my everyday loop, troubleshooting | When setup or commands change | Reference |
| 🗣️ `09-interview-prep.md` | Pitches (30 s / 2 min / 10 min), best stories, question bank, numbers, traps, mock-interview log | After milestones and mock interviews | Short |
| 📚 `glossary.md` | Every term in plain words, with where it's used | When a new term comes up | Table |
| 🧰 `scripts/` | Small scripts that reproduce a bug or prove a fix, linked from the story | When needed | Code |
| 🖼️ `images/` | Screenshots, before/after pictures | When needed | |

Only create a file when there's something real to put in it. Headings with nothing under them yet are fine; filler text isn't.

---

## 🛠️ 4. Setting it up

When I say "set up the chronicle", or a session starts and there's no `chronicle/` folder, offer to set it up. Then:

**Step 1. Ask me these questions, all in one message:**
1. 🎯 What is the project, who is it for, and why am I building it (a course, a hackathon, a job, open source, curiosity)?
2. 🚦 What's done, what's in progress, and what's next?
3. 🧗 *For an existing project:* which problems do I remember as the hardest, and which decisions did I make and why?
4. 🔒 Should the chronicle be **committed** to git (good for a portfolio) or kept **local only**?
5. 👥 Is anyone else working on it? The story should say "I" for my work and name others for theirs.

**Step 2. Hook it in.** Add the line `@CHRONICLE.md` to the project's `CLAUDE.md`, and create that file with just this line if it doesn't exist. Then every future session loads these rules. If `CLAUDE.md` is shared with other people and the chronicle stays local, ask me before you edit it.

**Step 3. Git.** If the chronicle is committed, it's ordinary files and the project's own commit rules apply. If it's local only, add `chronicle/` and `CHRONICLE.md` to `.git/info/exclude`. That file is local and never committed. Don't use `.gitignore`, because changing it is itself a committed change.

**Step 4. Create the files.**
- **New project:** write `START_HERE.md`, `devlog.md` (first entry: today, the setup) and `01-the-project.md` from my answers, plus the other files with their headings.
- **Existing project:** also read the README, the main code, dependency and config files, the tests, and the history (`git log --reverse --stat`, then the larger commits in detail). From those:
  - write `02-architecture.md`, `08-workflow.md`, `07-testing.md` and the concept files from the code as it is now;
  - rebuild the chapters from the history and my answers. Mark each rebuilt chapter with `> [!NOTE] Reconstructed from git history on YYYY-MM-DD`;
  - **never invent reasons.** Where a reason isn't known, write *"(reason not recorded)"* and add it to **❓ Open questions** in `START_HERE.md`.

**Step 5. Show me** what you created, and ask the open questions.

## 🔄 5. Keeping it current

### The rhythm of a session

| When | What to do |
|---|---|
| ▶️ **A session starts** | Read `START_HERE.md`, the last devlog entry and the open problems, so you know where we are. Don't write anything yet. If the chronicle is behind (for example, there are commits after the last devlog entry), offer to catch up from `git log`. |
| 🛠️ **During work** | Add to today's devlog entry as things happen. Record a **problem** in `04` as soon as it appears, including what we believed at that moment, even before it's fixed. Record a **decision** in `06` when it's made. Create a **concept** file the first time I need one. |
| ⏹️ **A task ends** | Before your final reply, complete the devlog entry (done, problems, decisions, next), then end the reply with the 📜 line. |
| 🏁 **A milestone is done** | Close the chapter: write it from the devlog, then update `START_HERE.md` (status, badges, timeline, learning path, lessons), `09-interview-prep.md`, and `02-architecture.md` if the design changed. |

### What to update when

| Event | Update |
|---|---|
| 🐛 A bug, wrong assumption or dead end, **found by me or by you (Claude)** | `04` immediately (marked 🔧 open), the devlog, and later the chapter |
| ✅ It's fixed | The same entry: root cause, fix, proof, lesson. Then `07` if a test was added. |
| ⚖️ A real choice (a library, a design, a data structure, an algorithm, a trade-off) | `06`, and `02` if the structure changed |
| 🧠 A concept I don't already know | A new file in `05-concepts/`, linked from the chapter; new terms go in `glossary.md` |
| 🧪 Tests added or changed | `07` |
| ⚙️ Setup, commands or deployment changed | `08` |
| 📊 Something measured (speed, size, accuracy, test count) | The chapter, the numbers list in `09`, and the badges in START_HERE |
| ⭐ Something interview-worthy (a hard bug, a big trade-off, a measured improvement, feedback I acted on) | `09` |

### Rules
- ⏱️ **Same turn.** Update the chronicle as part of the work, before your final reply, never "later".
- ⚖️ **Keep it in proportion.** A typo fix needs no entry; fold small things into the devlog.
- 🔁 **Don't rewrite history.** When something proves an earlier statement wrong, keep the statement and add a note pointing to the correction, for example `> [!NOTE] Later: this turned out to be wrong, see [M4](…).` How I was wrong is part of the story.
- 🤖 **Your mistakes count too.** If a suggestion of yours was wrong, record it the same way. I need to know where things went wrong, whoever caused it.
- 🧩 **Catch up honestly.** If work happened without updates, rebuild it from `git log` and `git diff`, and mark it as reconstructed.

---

## ✍️ 6. How to write

### 📖 The story voice (chapters, problem entries, the project file)
- Write in the first person, the way I'd tell it in an interview: *"I did X, because Y."* Never just "I did X".
- Mostly prose, with code. Use tables only where they really help.
- Every chapter follows these beats:

  🧭 where things stood → 🤔 what I knew and didn't → ⚖️ the options and why I chose one → 🛠️ building it → 🐛 what went wrong (why it looked right, how I found out, why my checks missed it) → 🔧 the fix → 🧪 the proof → 💡 the lesson

- **Include the wrong turns and dead ends**, with the reasoning that made them look right. A story with no mistakes isn't believable and teaches nothing.

### 💻 Code and output
- Keep snippets short (about 20 lines at most), and always give **the file path and the commit or date**, because code changes later.
- When code changes, show **before and after side by side** (template T13), one table per changed place.
- Show **real output**: error messages and test results, before and after. Put long output in a collapsible `<details>` block.
- Scripts that reproduce a bug or prove a fix go in `chronicle/scripts/`. Link them, and give the exact command to run each one from the project root.

### 🧠 Concepts: explained in layers
Each concept goes from simple to deep, so I can stop at the level I need:

**💬 One sentence** → **🎯 the problem it solves here** → **🗣️ plain words, compared with something I already know** (for example "like a hash map, but…") → **🔬 how it works in depth** → **🧩 how this project uses it** → **⚠️ pitfalls** → **❓ interview questions** → **🎓 test yourself**

Number concepts in the order the build first needed them. Reading them in order then follows the build, and each one links to the chapter where it first appears.

### 📊 Facts and numbers
- Write dates in full (`YYYY-MM-DD`), and give commit hashes where git is used.
- Use real, measured numbers, and say how and when they were measured. **Never invent a number.** If it wasn't measured, leave it out or measure it.

### 🤝 Honesty
- Use "I" for my work. Name other people, or say "we", for theirs. Never claim someone else's work.
- Never invent reasoning, results or experience. Unknown reasons become ❓ open questions.
- **AI:** it's fine to say an idea came from Claude. The chronicle's job is to explain it well enough for me to defend it. `09` keeps an honest answer to *"Did you use AI, and how?"*.

### 🔒 Safety
Never put secrets, API keys, passwords, tokens, personal data or private URLs in the chronicle. Redact them in snippets and output (`sk-…REDACTED`).

---

## 🎨 7. Style guide

### Emoji legend
Use these consistently, at most one per heading.

| | Means | | Means | | Means |
|---|---|---|---|---|---|
| 📍 | start, the map | 🐛 | a problem | 🧠 | a concept |
| 📒 | the devlog | 🔍 | investigating | 🏗️ | architecture |
| 🎯 | a goal | 🔧 | a fix | ⚙️ | workflow |
| 🧭 | context | 🧪 | a test, proof | 🗣️ | interview |
| 🤔 | reasoning | ✅ | works, fixed | 📊 | numbers |
| ⚖️ | a decision, trade-off | ❌ | broken, wrong | ⚠️ | a pitfall |
| 🛠️ | building | 💡 | a lesson | ❓ | an open question |
| 📖 | a story chapter | 🔁 | changed later | ⏳ | in progress |

### Callout boxes
These are GitHub alerts. They show as coloured boxes on GitHub and as plain quotes elsewhere.

| Use | For |
|---|---|
| `> [!NOTE]` | Context, background, and later corrections |
| `> [!TIP]` | 💡 Lessons |
| `> [!IMPORTANT]` | The single key idea of a chapter or concept (at most one per file) |
| `> [!WARNING]` | Pitfalls and things that break |
| `> [!CAUTION]` | Costly mistakes (lost data, security problems) |
| `> 🗣️ **In an interview:** "…"` | A ready-to-say line at the end of a chapter |

### Everything else
- **File header:** a centred title with its emoji, then one italic line saying what the file is. `START_HERE.md` also gets [shields.io](https://shields.io) badges (status, stack, tests). Update them along with the status.
- **Navigation bar** under every title: `← previous · 📍 START_HERE · next →`.
- **Collapsible `<details>` blocks** for long output, full logs, quiz answers and anything optional.
- **Status markers:** ✅ done · 🔧 open · ⏳ in progress · ❌ abandoned · 🔁 replaced.
- **Tables** for comparisons, timelines and indexes. **Prose** for reasoning.
- **Horizontal rules** (`---`) between the major parts of a long file.
- **Don't overdo it.** Decoration helps me scan, but the prose carries the story.

---

## 📐 8. Templates

Each template shows the structure and the decoration. Fill in the parts in `<…>` and drop the sections that don't apply.

<details>
<summary><b>T1 · 📍 START_HERE.md</b></summary>

````markdown
<div align="center">

# 📍 <Project name>

**<One line: what it does, for whom>**

![status](https://img.shields.io/badge/status-in_progress-yellow) ![stack](https://img.shields.io/badge/stack-<Python_|_FastAPI>-blue) ![tests](https://img.shields.io/badge/tests-<45>_passing-brightgreen)

</div>

> [!NOTE]
> **Start here.** What this project is, where it stands, and the order to read everything in.

## 🧭 At a glance
| | |
|---|---|
| 🎯 **What** | |
| 🧰 **Stack** | |
| 📦 **Repo** | |
| 🚦 **Status** | *(as of YYYY-MM-DD)* |
| 📊 **Size** | lines of code, tests, chapters |

## 📖 In one paragraph
The problem → what I built → how it works → where it stands now.

## 🛤️ Learning path
| # | Read | You'll learn | ⏱️ |
|---|---|---|---|
| 1 | 🎯 [The project](01-the-project.md) | why it exists | 5 min |
| 2 | 🏗️ [Architecture](02-architecture.md) | how it fits together | 10 min |
| 3 | 🧠 [Concept 01: …](05-concepts/01-….md) | what chapter 1 needs | |
| 4 | 📖 [Chapter 1: …](03-story/01-….md) | | |
| … | | | |
| ★ | 🗣️ [Interview prep](09-interview-prep.md) | how to tell it | |

🔎 **Look up any time:** 🐛 [Problems](04-problems-and-mistakes.md) · ⚖️ [Decisions](06-decisions.md) · 🧪 [Testing](07-testing.md) · ⚙️ [Workflow](08-workflow.md) · 📒 [Devlog](devlog.md) · 📚 [Glossary](glossary.md)

> [!TIP]
> **Only 10 minutes before an interview?** Read the 2-minute pitch and the top three stories in [interview prep](09-interview-prep.md).

## ⏱️ Timeline
| Date | What happened | Read |
|---|---|---|

## 💡 Top lessons
1. <lesson> → [M3](04-problems-and-mistakes.md#m3-…)

## ❓ Open questions for me
- [ ] <Why did I choose …? (reason not recorded)>

## 🗂️ Other files
| File | What it is | Used in |
|---|---|---|
````
</details>

<details>
<summary><b>T2 · 📒 devlog.md</b> (one entry per session, newest at the bottom)</summary>

````markdown
# 📒 Devlog
*Dated notes from every session, written while the work happened. Chapters are written from these.*

← 📍 [START_HERE](START_HERE.md)

---

## 📅 YYYY-MM-DD · <the session's goal>
- 🎯 **Goal:** what I set out to do
- 🛠️ **Done:** what changed (commits `abc1234`)
- 🤔 **Thinking at the time:** what I expected, what surprised me, why I went this way
- 🐛 **Problems:** [M3](04-problems-and-mistakes.md#m3-…) 🔧 open · [M2](…) ✅ fixed
- ⚖️ **Decisions:** [D4](06-decisions.md#d4-…)
- 🧠 **New concepts:** [06 LRU cache](05-concepts/06-lru-cache.md)
- ➡️ **Next:** what to do next session
````
</details>

<details>
<summary><b>T3 · 🎯 01-the-project.md</b></summary>

````markdown
<div align="center">

# 🎯 The project

*Why it exists, who it's for, and what "done" means.*

</div>

← 📍 [START_HERE](START_HERE.md) · [🏗️ Architecture](02-architecture.md) →

## 😣 The problem
Who has it, what it costs them, how they cope today.

## 💭 Why I built it
The real reason, and what I wanted to learn.

## 🎯 Goals
- [ ] <goal>: how I'll know it's met

## 📏 Scope
| ✅ In | ❌ Out, and why |
|---|---|

## 🧱 Constraints
Time, skills, money, hardware, rules.

## 🏁 The result
What it can do now: screenshots, demo link, numbers.
````
</details>

<details>
<summary><b>T4 · 🏗️ 02-architecture.md</b></summary>

````markdown
<div align="center">

# 🏗️ Architecture

*How the system fits together, and why it's built this way.*

</div>

← [🎯 The project](01-the-project.md) · 📍 [START_HERE](START_HERE.md) · [📖 Chapter 1](03-story/01-….md) →

> [!IMPORTANT]
> **In one paragraph:** <the whole design in plain words>

## 🗺️ The big picture
```
ASCII diagram: components as boxes, arrows for data and calls
```

## 🧩 Components
| Component | Its job | Key files | Talks to |
|---|---|---|---|

## 🎬 One request, step by step
What happens when <a user does the main thing>, from input to output. Each step names the file and function.

## 🗃️ Data model
The main entities, how they relate, and where they're stored.

## 🧰 Tech stack
| Choice | Why | Alternative I considered | Decision |
|---|---|---|---|
| | | | [D1](06-decisions.md#d1-…) |

## 📂 Code map
```
src/
├── <folder>/   one line about what's inside
```

## 🔁 How the design changed
| Version | What changed | Why | Chapter |
|---|---|---|---|

## 📈 Limits, and what I'd change at scale
What breaks at 10× and 100× the users or data, and what I'd do about it.
````
</details>

<details>
<summary><b>T5 · 📖 03-story/NN-&lt;name&gt;.md</b> (a chapter)</summary>

````markdown
<div align="center">

# 📖 Chapter NN: <what I built or solved>

*YYYY-MM-DD → YYYY-MM-DD · commits `abc1234`…`def5678`*

</div>

← [Chapter NN-1](…) · 📍 [START_HERE](../START_HERE.md) · [Chapter NN+1](…) →

> [!NOTE]
> **Read first:** 🧠 [concept NN](../05-concepts/NN-….md) · **Problems here:** 🐛 [M3](../04-problems-and-mistakes.md#m3-…) · **Decisions:** ⚖️ [D2](../06-decisions.md#d2-…)

## 🧭 Where things stood
## 🤔 What I knew, and what I didn't
## ⚖️ The options, and why I chose this one
## 🛠️ Building it

## 🐛 What went wrong
### <Problem name>
**What I saw**, **what I thought and why it seemed right**, **how I found the real cause**, **why my checks missed it**.
Tell it as a story, then show the fix (before and after, side by side) and the proof.

## 🧪 How I proved it works

## 🗺️ The journey in one table
| | First try | Second try | Final |
|---|---|---|---|
| <check> | ❌ | ✅ | ✅ |

> [!TIP]
> **💡 What I took away:** <a lesson I can reuse in other projects>

> 🗣️ **In an interview:** "<the chapter in 30 seconds>"

## 🎓 Test yourself
<details><summary>❓ <A question about this chapter></summary>

<The answer, with a link.>
</details>
````
</details>

<details>
<summary><b>T6 · 🐛 04-problems-and-mistakes.md</b></summary>

````markdown
<div align="center">

# 🐛 Problems and mistakes

*Every bug, wrong assumption and dead end, including the ones that came from Claude.*

</div>

← 📍 [START_HERE](START_HERE.md)

## 📋 Index
| # | Date | Type | What went wrong | Found by | Status |
|---|---|---|---|---|---|
| [M1](#m1-…) | YYYY-MM-DD | 🤔 wrong assumption | | 🧪 a test | ✅ fixed `abc1234` |

**Types:** 🐛 bug · 🤔 wrong assumption · 🕳️ dead end · 🧪 missing test · ⚙️ setup · 🏗️ design flaw · 📚 misunderstood library · 🔁 process
**Found by:** 🧪 a test · 👀 a review · 💥 a crash · 🙋 a user · 📊 a number that didn't add up · 🤖 Claude

## 🔁 Patterns
*Mistakes that keep coming back, and the habit that prevents each one.*

---

## M1: <short name>
> *🤔 wrong assumption · found YYYY-MM-DD in [📖 chapter NN](03-story/NN-….md) · ✅ fixed in `abc1234`*

- 👀 **What I saw:** the symptom, with the exact error or output.
- 🤔 **What I believed, and why it looked right:**
- 🔍 **How I found out:**
- 🕳️ **Why it slipped through:** why the tests or checks I had didn't catch it.
- 🎯 **Root cause:**
- 🔧 **The fix:** a before/after table (T13).
- 🧪 **Proof:** the test or script that fails before and passes after, with both outputs.

> [!TIP]
> 💡 **Lesson:** <one sentence I can reuse in other projects>
````
</details>

<details>
<summary><b>T7 · 🧠 05-concepts/NN-&lt;name&gt;.md</b></summary>

````markdown
<div align="center">

# 🧠 Concept NN: <name>

*First needed in [📖 chapter NN](../03-story/NN-….md) · related: [concept MM](MM-….md) · difficulty ⭐⭐☆*

</div>

← [Concept NN-1](…) · 📍 [START_HERE](../START_HERE.md) · [Concept NN+1](…) →

> [!IMPORTANT]
> 💬 **In one sentence:** <…>

## 🎯 The problem it solves here
## 🗣️ In plain words
<Compare it with something I already know.>
## 🔬 How it works
<Go deeper, with a small example or an ASCII diagram.>
## 🧩 How this project uses it
```<language>
// <path/to/file> (commit abc1234)
```
## ⚠️ Pitfalls
<Including ones we hit; link their M entries.>
## ❓ Interview questions
<details><summary>Q: <…>?</summary>

<A short answer.>
</details>

## 🎓 Test yourself
<details><summary>❓ <…></summary>

<The answer.>
</details>

## 🔗 Learn more
<One or two official links.>
````
</details>

<details>
<summary><b>T8 · ⚖️ 06-decisions.md</b></summary>

````markdown
<div align="center">

# ⚖️ Decisions

*Every real choice: what forced it, the options, and the trade-off I accepted.*

</div>

← 📍 [START_HERE](START_HERE.md)

| # | Date | Decision | Status |
|---|---|---|---|
| [D1](#d1-…) | YYYY-MM-DD | | ✅ still holds · 🔁 replaced by D7 |

---

## D1: <the choice>
> *YYYY-MM-DD · [📖 chapter NN](03-story/NN-….md) · ✅ still holds*

🧭 **Context:** what forced a choice.

| Option | 👍 For | 👎 Against |
|---|---|---|
| A | | |
| B | | |

✅ **I chose** A, **because** …
⚖️ **The trade-off I accepted:** …
🔁 **Would I choose it again?** *(added later; keep the earlier answers)*
````
</details>

<details>
<summary><b>T9 · 🧪 07-testing.md</b></summary>

````markdown
<div align="center">

# 🧪 Testing

*How I know it works.*

</div>

← 📍 [START_HERE](START_HERE.md)

## 🧭 My approach, and why
## ▶️ How to run the tests
```powershell
<command>
```
## ⭐ The tests that matter
| Test | What it checks | Why it matters | Fails without the fix? |
|---|---|---|---|
| `test_name` | | | ✅ proven at `abc1234` |

## 🔬 Proof
For each important fix: the test on the old code (❌ with its output) and on the new code (✅).

## 📊 Numbers
Test count, run time, and coverage if measured, with the date.

## ⚠️ Gaps
What isn't tested, the risk, and what I'd add.
````
</details>

<details>
<summary><b>T10 · ⚙️ 08-workflow.md</b></summary>

````markdown
<div align="center">

# ⚙️ Workflow

*From a fresh machine to a running project, and how I work day to day.*

</div>

← 📍 [START_HERE](START_HERE.md)

## 🖥️ Setup from zero
Exact commands for my shell, in order, each with what it does and why.

## ▶️ Run it
## 🔁 My everyday loop
branch → code → test → commit → review → merge, and the rules I follow.
## 🚀 Build and deploy
## 🩹 Troubleshooting
| Problem I hit | Cause | Fix |
|---|---|---|

## ⌨️ Commands reference
````
</details>

<details>
<summary><b>T11 · 🗣️ 09-interview-prep.md</b></summary>

````markdown
<div align="center">

# 🗣️ Interview prep

*How to tell this project in 30 seconds, 2 minutes, or 2 hours.*

</div>

← 📍 [START_HERE](START_HERE.md)

## ⏱️ In 30 seconds
> "…"

## ⏱️ In 2 minutes
## ⏱️ In 10 minutes
Walk through the architecture diagram → one hard problem → one trade-off → the result, with numbers.

## ⭐ My best stories
### ⭐ <Title> · *<the hardest bug>*
- **Situation:** … **Task:** … **Action:** … **Result:** … *(with a number)*
- **Likely follow-ups:** <question> → <my answer>
- 📖 Full story: [chapter NN](03-story/NN-….md) · [M3](04-problems-and-mistakes.md#m3-…)

*(3 to 5 stories: the hardest bug · a mistake I made and recovered from · a trade-off · something I measured and improved · feedback I acted on)*

## ❓ Question bank
<details><summary>🧑 Behavioural</summary>

</details>
<details><summary>🔧 Technical deep-dive</summary>

</details>
<details><summary>🏗️ System design and scale</summary>

</details>
<details><summary>🐛 Debugging</summary>

</details>
<details><summary>🤖 Using AI tools</summary>

What I used it for, how I checked its work, and an example where it was wrong.
</details>

Always cover: Why this stack? · Walk me through what happens when … · How did you test it? · What was hardest? · What would you change? · How would it handle 100× the load? · What about security?

## 📊 Numbers to remember
## 🗺️ Topics I can talk about for hours
| Topic | Reread |
|---|---|

## 🔄 What I'd do differently

## 🚩 Traps to avoid
Taking credit for others' work · blaming tools or teammates · inventing numbers · "the AI did it" without being able to explain it · memorised answers with no example.

## 📝 Mock interview log
| Date | Weak spot | Better answer now in |
|---|---|---|
````
</details>

<details>
<summary><b>T12 · 📚 glossary.md</b></summary>

````markdown
<div align="center">

# 📚 Glossary

*Every term, in plain words.*

</div>

← 📍 [START_HERE](START_HERE.md)

| Term | In plain words | Where it shows up |
|---|---|---|
| | | [concept 03](05-concepts/03-….md) · [chapter 2](03-story/02-….md) |

*(Keep it in alphabetical order.)*
````
</details>

<details>
<summary><b>T13 · Before and after, side by side</b></summary>

Use one table per changed place. The blank lines around the code fences are needed for the code to display inside the table.

````markdown
<table>
<tr><th>❌ Before (<commit, or "my first attempt">)</th><th>✅ After (<commit>)</th></tr>
<tr>
<td>

```python
old code
```

</td>
<td>

```python
new code
```

</td>
</tr>
</table>

*`path/to/file.py`, in `function_name`*
````
</details>

---

## ✅ 9. Quality checklist

Run through this before ending any turn that changed the chronicle, and fully when I say "audit the chronicle":

- [ ] 📍 `START_HERE.md` is current: status, badges, timeline. Every file is listed, and the learning path is in build order.
- [ ] 🔗 Every file has its navigation bar, and every relative link works.
- [ ] 📒 Today's devlog entry exists and ends with ➡️ **Next**.
- [ ] 🐛 Every problem has all its parts (or is marked 🔧 open), including its 💡 lesson.
- [ ] 💻 Every code change in the story has a before/after table with its path and commit.
- [ ] 📊 Every number was measured, with a date.
- [ ] 🤝 Nothing is invented. Unknown reasons are ❓ open questions, and other people's work is credited to them.
- [ ] 🔁 Corrections are marked and linked, not silently rewritten.
- [ ] 🔒 There are no secrets or personal data.
- [ ] 🎨 The style follows section 7.

## 🚫 10. Never

- 🚫 Put secrets, credentials or personal data in the chronicle.
- 🚫 Invent reasons, results, numbers or experience.
- 🚫 Delete or hide a mistake to make the story look better.
- 🚫 Let `START_HERE.md` fall behind the work.
- 🚫 Put chronicle files inside the project's source folders, or mix them with user documentation.
- 🚫 Commit or push unless the project's rules or I say so.

---

<div align="center">

📜 **CHRONICLE** v1.0 · *Every project is a story. Write it down while it happens.*

</div>
