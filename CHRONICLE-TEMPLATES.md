<div align="center">

# 📐 CHRONICLE templates

*The file templates for [`CHRONICLE.md`](CHRONICLE.md). Claude reads this file whenever it creates a chronicle file.*

`v2.1` · keep this file in the same folder as `CHRONICLE.md` (`CHRONICLE-KIT/`)

</div>

---

Each template shows the structure and the decoration. Fill in the parts in `<…>` and drop the sections that don't apply. Links from a subfolder to project files go up two levels (`../../src/…`), and from `03-code-tour/modules/` or `05-concepts/details/` up three (`../../../src/…`).

| | Template | | Template |
|---|---|---|---|
| [T1](#t1--start_heremd) | 📍 `START_HERE.md` | [T12](#t12--07-decisionsmd) | ⚖️ `07-decisions.md` |
| [T2](#t2--roadmapmd) | 🧭 `roadmap.md` | [T13](#t13--08-testingmd) | 🧪 `08-testing.md` |
| [T3](#t3--devlogmd) | 📒 `devlog.md` | [T14](#t14--09-workflowmd) | ⚙️ `09-workflow.md` |
| [T4](#t4--01-the-projectmd) | 🎯 `01-the-project.md` | [T15](#t15--10-on-your-ownmd) | 🧗 `10-on-your-own.md` |
| [T5](#t5--02-architecturemd) | 🏗️ `02-architecture.md` | [T16](#t16--11-interview-prepmd) | 🗣️ `11-interview-prep.md` |
| [T6](#t6--03-code-tour00-repo-tourmd) | 🔎 repo tour | [T17](#t17--before-and-after-side-by-side-and-the-glossary) | before/after · glossary |
| [T7](#t7--03-code-tournn-partmd) | 🔎 code tour | [T18](#t18--05-conceptsdetailsnn-topicmd) | 🔬 detailed notes |
| [T8](#t8--04-story00-the-whole-storymd) | 📖 the whole story | [T19](#t19--03-code-tourmodulesnn-partmd) | 🔬 walkthrough |
| [T9](#t9--04-storynn-milestonemd) | 📖 a chapter | [T20](#t20--numbersmd) | 📊 `numbers.md` |
| [T10](#t10--05-conceptsnn-conceptmd) | 🧠 a concept | [T21](#t21--scriptscheck_linkspy) | 🧰 `check_links.py` |
| [T11](#t11--06-problems-and-mistakesmd) | 🐛 problems | [T22](#t22--readmemd-index-for-images-and-archive) | 🖼️🗄️ folder index |

Also here: the [🎨 style reference](#-style-reference) (emoji legend and callouts) and [🆕 what changed in v2.1](#-what-changed-in-v21).

---

## 🎨 Style reference

*The emoji legend and the callout boxes that [`CHRONICLE.md`](CHRONICLE.md) section 8 refers to.*

### Emoji legend
Use these consistently, at most one per heading.

| | Means | | Means | | Means |
|---|---|---|---|---|---|
| 📍 | start, the map | 🐛 | a problem | 🧠 | a concept (depth 2) |
| 🧭 | the plan, context | 🔍 | investigating | 🏗️ | architecture |
| 📒 | the devlog | 🔧 | a fix | 🔎 | a code tour (depth 2) |
| 🎯 | a goal | 🧪 | a test, proof | ⚙️ | workflow |
| 🤔 | reasoning | ✅ | works, done, written | 🗣️ | interview |
| ⚖️ | a decision, trade-off | ❌ | broken, wrong | 📊 | numbers |
| 🛠️ | building | 💡 | a lesson | ⚠️ | a pitfall |
| 📖 | a story | 🔒 | locked | ❓ | an open question |
| 🔬 | every detail (depth 3) | 🗄️ | the archive | 🖼️ | images |

### Callout boxes
These are GitHub alerts. They show as coloured boxes on GitHub and as plain quotes elsewhere.

| Use | For |
|---|---|
| `> [!NOTE]` | Context, background, and later corrections |
| `> [!TIP]` | 💡 Lessons and learning checkpoints |
| `> [!IMPORTANT]` | The single key idea of a file, or the roadmap's **Now:** line (at most one per file) |
| `> [!WARNING]` | Pitfalls and things that break |
| `> [!CAUTION]` | Costly mistakes (lost data, security problems) |
| `> 🗣️ **In an interview:** "…"` | A ready-to-say line at the end of a chapter |

---

## T1 · START_HERE.md

````markdown
<div align="center">

# 📍 <Project name>

**<One line: what it does, for whom>**

![status](https://img.shields.io/badge/status-in_progress-yellow) ![stack](https://img.shields.io/badge/stack-<Python_|_FastAPI>-blue) ![tests](https://img.shields.io/badge/tests-<45>_passing-brightgreen)

</div>

> [!NOTE]
> **Start here.** The map of the whole chronicle: what this project is, where it stands, and what to read in what order. "I" means me, the owner.

## 🧭 At a glance
| | |
|---|---|
| 🎯 **What** | |
| 👀 **For** | who I'll explain it to |
| 🧰 **Stack** | |
| 📦 **Repo** | |
| 🚦 **Now** | <the roadmap's Now line> *(as of YYYY-MM-DD)* |
| 📊 **Size** | lines of code, tests, chapters ([numbers](numbers.md)) |

## 📖 In one paragraph
The problem → what I built → how it works → where it stands now.

---

## 🗂️ How this folder is organised
```
chronicle/
├── START_HERE.md        you are here: the map and the reading order
├── <file or folder>     one line each, exactly as the folder is now
└── ...
```

| Depth | 📖 What happened, and why | 🔎 How the code works | 🧠 The ideas behind it |
|---|---|---|---|
| **1 · One page** | [The whole story](04-story/00-the-whole-story.md) | [Repo tour](03-code-tour/00-repo-tour.md) + [architecture](02-architecture.md) | [Glossary](glossary.md) |
| **2 · One part** | A [chapter](04-story/01-….md) | A [code tour](03-code-tour/01-….md) | A [concept](05-concepts/01-….md) |
| **3 · Every detail** | Its [problems](06-problems-and-mistakes.md) (M) and [decisions](07-decisions.md) (D) | Its 🔬 [walkthrough](03-code-tour/modules/01-….md) | Its 🔬 [detailed notes](05-concepts/details/01-….md) |

## 🚦 Pick a route
| If you want to… | Read, in this order | Time |
|---|---|---|
| ⏱️ **Get it in 10 minutes** | [The pitch](11-interview-prep.md) → [the whole story](04-story/00-the-whole-story.md) | ~N min |
| 📖 **Hear how I built it**: what went wrong, how I found out, how I fixed it | [The project](01-the-project.md) → [the whole story](04-story/00-the-whole-story.md) → the chapters in order, opening their 🐛 links → the [patterns](06-problems-and-mistakes.md#-patterns) | ~N h |
| 🔎 **Understand the code** | [Repo tour](03-code-tour/00-repo-tour.md) → [architecture](02-architecture.md) → the code tours in order, real files open → their 🔬 walkthroughs | ~N h, +N h |
| 🧠 **Learn all of it** | The [learning path](#%EF%B8%8F-learning-path), stage by stage | ~N h, +N h deeper |
| 🛠️ **Run it or change it** | [Workflow](09-workflow.md) → [testing](08-testing.md) → [roadmap](roadmap.md) | ~N min |
| ❓ **Look one thing up** | [Glossary](glossary.md) · [problems index](06-problems-and-mistakes.md#-index) · [decisions](07-decisions.md) · [numbers](numbers.md) · [devlog](devlog.md) | |

*Times are the words in those files at about 150 words a minute, counted YYYY-MM-DD.*

## 📚 How to study one part
1. Read its 🧠 concept, then its 📖 chapter.
2. Read its 🔎 code tour **next to the real files**.
3. Answer the 🎓 questions without looking.
4. Do one 🛠️ *Try it* exercise.
5. Explain it out loud in 60 seconds.
6. 🔬 For every detail: its walkthrough and its detailed notes.

---

## 🛤️ Learning path

### Stage 1 · The big picture *(~N min)*
- [ ] 🎯 [The project](01-the-project.md): why it exists · ✅
- [ ] 📖 [The whole story](04-story/00-the-whole-story.md): the project in one read · ✅
- [ ] 🏗️ [Architecture](02-architecture.md): how it fits together · 🔄
- [ ] 🔎 [Repo tour](03-code-tour/00-repo-tour.md): every file in one line · ✅

> [!TIP]
> **Checkpoint:** without notes, I can explain what the project does, its main parts, and how one request flows through them.

### Stage 2 · <Phase or milestone> *(~N min, +N min deeper)*
- [ ] 🧠 [Concept 01: …](05-concepts/01-….md) · ✅
- [ ] 📖 [Chapter 1: …](04-story/01-….md) · ✅ · 🐛 [M1–M6](06-problems-and-mistakes.md#m1-…) · ⚖️ [D1–D3](07-decisions.md#d1-…)
- [ ] 🔎 [Code tour 01: …](03-code-tour/01-….md) · ⏳
- [ ] 🔬 Deeper: [details 01](05-concepts/details/01-….md) · [walkthrough 01](03-code-tour/modules/01-….md) · ⏳

> [!TIP]
> **Checkpoint:** <what I should now be able to explain without notes>

### Final stage · Owning it
- [ ] 🧪 [Testing](08-testing.md) · 🧗 [On my own](10-on-your-own.md) · 🗣️ [Interview prep](11-interview-prep.md)

*Status: ✅ written · 🔄 partly written · ⏳ written when we get there*

> [!TIP]
> **Only 10 minutes before an interview?** Read the 2-minute pitch and the top three stories in [interview prep](11-interview-prep.md).

---

## ⏱️ Timeline
| Date | What happened | Read |
|---|---|---|

## 💡 Top lessons
1. <lesson> → [M3](06-problems-and-mistakes.md#m3-…)

## ❓ Open questions for me
- [ ] <Why did I choose …? (reason not recorded)>

## 🗂️ Other files
| File | What it is | Used in |
|---|---|---|
````

## T2 · roadmap.md

````markdown
<div align="center">

# 🧭 Roadmap

*The plan, and exactly where we are in it.*

</div>

← 📍 [START_HERE](START_HERE.md)

> [!IMPORTANT]
> **Now:** Phase 2, step 2.2 (<what>). **Next:** step 2.3 (<what>). *(YYYY-MM-DD)*

## 🎯 Goal
<One sentence.> · **Deadline:** YYYY-MM-DD · **Time:** ~N hours a week · **Budget:** <free tools only>

## 🏁 What "done" means
- **Must have (never cut):** …
- **Cut first if we fall behind:** 1. … 2. …

## 🔒 Locked decisions
These are settled, so we don't re-argue them: [D1](07-decisions.md#d1-…) <choice> · [D2](…) <choice>

## 📅 Phases at a glance
| Phase | What | Dates | Status |
|---|---|---|---|
| 1 | | YYYY-MM-DD → YYYY-MM-DD | ✅ |
| 2 | | YYYY-MM-DD → | ⏳ |

---

## Phase 2: <name>
**Done when:** <a check anyone could run> · **Cut line:** <what goes first>

- [x] **2.1** <step> · ✅ YYYY-MM-DD · <one-line result, with a number>
- [ ] **2.2** <step> · ⏳ *now*
- [ ] **2.3** <step>

## 🔄 Re-plans
| Date | What changed in the plan | Why |
|---|---|---|
````

## T3 · devlog.md

*One entry per session, newest at the bottom.*

````markdown
# 📒 Devlog
*Dated notes from every session, written while the work happened. Chapters are written from these.*

← 📍 [START_HERE](START_HERE.md)

---

## 📅 YYYY-MM-DD · <the session's goal>
- 🎯 **Goal:** what I set out to do (roadmap step 2.2)
- 🛠️ **Done:** what changed (commits `abc1234`)
- 🤔 **Thinking at the time:** what I expected, what surprised me, why I went this way
- ✅ **Verified:** what was checked, and how (the command, the test, the screenshot); links: N checked, 0 broken
- 🐛 **Problems:** [M3](06-problems-and-mistakes.md#m3-…) 🔧 open · [M2](…) ✅ fixed
- ⚖️ **Decisions:** [D4](07-decisions.md#d4-…)
- 🧠 **New concepts:** [06 LRU cache](05-concepts/06-lru-cache.md) · 🔬 [details](05-concepts/details/03-….md)
- 📊 **Numbers:** [N7 cache hit rate](numbers.md) 61% → 88%
- ➡️ **Next:** what to do next session
````

## T4 · 01-the-project.md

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
What it can do now: screenshots, a demo link, the numbers (from [numbers.md](numbers.md)).
````

## T5 · 02-architecture.md

````markdown
<div align="center">

# 🏗️ Architecture

*How the system fits together, and why it's built this way.*

</div>

← [🎯 The project](01-the-project.md) · 📍 [START_HERE](START_HERE.md) · [🔎 Repo tour](03-code-tour/00-repo-tour.md) →

> [!IMPORTANT]
> **In one paragraph:** <the whole design in plain words>

## 🗺️ The big picture
```
ASCII diagram: components as boxes, arrows for data and calls
```

## 🧩 Components
| Component | Its job | Key files | Talks to | Tour |
|---|---|---|---|---|
| | | | | [🔎 01](03-code-tour/01-….md) |

## 🎬 One request, step by step
What happens when <a user does the main thing>, from input to output. Each step names the file and function.

## 🗃️ Data model
The main entities, how they relate, and where they're stored.

## 🧰 Tech stack
| Choice | Why | Alternative I considered | Decision |
|---|---|---|---|
| | | | [D1](07-decisions.md#d1-…) |

## 🔁 How the design changed
| Version | What changed | Why | Chapter |
|---|---|---|---|

## 📈 Limits, and what I'd change at scale
What breaks at 10× and 100× the users or data, and what I'd do about it.
````

## T6 · 03-code-tour/00-repo-tour.md

````markdown
<div align="center">

# 🔎 Repo tour

*Every file and folder in one line, one piece of data followed end to end, and the everyday commands.*

</div>

← 📍 [START_HERE](../START_HERE.md) · [🔎 Tour 01](01-….md) →

## 📂 The map
```
<project>/
├── src/
│   ├── <file>      what it's for, in one line
│   └── ...
└── tests/
```

## 🧩 The parts
| Part | What it does | Used by | Tour | Walkthrough |
|---|---|---|---|---|
| | | | [01](01-….md) | [🔬 01](modules/01-….md) |

## 🎬 One piece of data, end to end
Follow one real input through the code: `<file>:<function>()` → `<file>:<function>()` → … → the output. Say what the data looks like at each step.

## ⌨️ Everyday commands
| Do | Command |
|---|---|
| Run it | |
| Test it | |
| Check the chronicle's links | `python chronicle/scripts/check_links.py .` |
````

## T7 · 03-code-tour/NN-part.md

*Depth 2: the overview of one part.*

````markdown
<div align="center">

# 🔎 Code tour NN: <part>

*Read this next to the real files.*

</div>

← [Tour NN-1](…) · 📍 [START_HERE](../START_HERE.md) · [Tour NN+1](…) →

> [!NOTE]
> **Files:** [`<path>`](../../<path>) · **Read first:** 🧠 [concept NN](../05-concepts/NN-….md) · **Built in:** 📖 [chapter NN](../04-story/NN-….md) · **Every function:** 🔬 [walkthrough NN](modules/NN-….md)

## 🎯 What it does
From the user's side, and how to run it:
```powershell
<command>
```

## 🔀 How data flows through it
```
input --> function_a() --> function_b() --> output
```

## 🔬 The main functions
### `function_a(<args>)`
What it does, and **why it's written this way**: the alternative, and when this would break. *(Every other function: [walkthrough NN](modules/NN-….md#…).)*

## 🧪 Tests that protect it
| Test | Guards against |
|---|---|

## 📊 Results
Real numbers (tests passing, counts, scores, timings), from [numbers.md](../numbers.md), with the date and the command.

## 🛠️ Try it
1. **Run:** <…>, and expect <…>.
2. **Change:** <…>. What happens, and why?
3. **Break on purpose:** <…>. Which test fails, and why?
````

## T8 · 04-story/00-the-whole-story.md

````markdown
<div align="center">

# 📖 The whole story

*The project from the start to now, on one page, week by week. The chapters have the details.*

</div>

← 📍 [START_HERE](../START_HERE.md) · [Chapter 1](01-….md) →

## Week 1 · YYYY-MM-DD · <theme>
A short paragraph in my voice: what I set out to do, what happened, what went wrong, what I learned. → [Chapter 1](01-….md)

## Week 2 · YYYY-MM-DD · <theme>
…

> 🗣️ **In an interview:** this page is my 10-minute version.
````

## T9 · 04-story/NN-milestone.md

*A chapter.*

````markdown
<div align="center">

# 📖 Chapter NN: <what I built or solved>

*YYYY-MM-DD → YYYY-MM-DD · roadmap steps 2.1–2.4 · commits `abc1234`…`def5678`*

</div>

← [Chapter NN-1](…) · 📍 [START_HERE](../START_HERE.md) · [Chapter NN+1](…) →

> [!NOTE]
> **Read first:** 🧠 [concept NN](../05-concepts/NN-….md) · **Code:** 🔎 [tour NN](../03-code-tour/NN-….md) · **Problems here:** 🐛 [M3](../06-problems-and-mistakes.md#m3-…) · **Decisions:** ⚖️ [D2](../07-decisions.md#d2-…)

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

## T10 · 05-concepts/NN-concept.md

*Depth 2: one idea, in layers.*

````markdown
<div align="center">

# 🧠 Concept NN: <name>

*First needed in [📖 chapter NN](../04-story/NN-….md) · related: [concept MM](MM-….md) · difficulty ⭐⭐☆*

</div>

← [Concept NN-1](…) · 📍 [START_HERE](../START_HERE.md) · [Concept NN+1](…) →

> [!IMPORTANT]
> 💬 **In one sentence:** <…>

## 🎯 The problem it solves here
## 🗣️ In plain words
<Compare it with something I already know. Define every new term.>
## 🔢 A worked example, with this project's numbers
<Real values from this project, step by step.>
## 🔬 How it works
<Go deeper, with an ASCII diagram if it helps.>
## 🧩 How this project uses it
```<language>
// <path/to/file> (commit abc1234)
```
## ⚖️ Alternatives, and when it would break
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

## 🔗 Sources
<Official docs or papers, with the date you checked them.>

## 🔬 Every detail
<Links to the exact sections of its detailed notes: [details NN §3](details/NN-….md#…).>
````

## T11 · 06-problems-and-mistakes.md

````markdown
<div align="center">

# 🐛 Problems and mistakes

*Every bug, wrong assumption and dead end, including the ones that came from Claude.*

</div>

← 📍 [START_HERE](START_HERE.md)

> [!TIP]
> **Check here before fixing anything.** We may have solved it already.

## 📋 Index
| # | Date | Type | What went wrong | Found by | Status |
|---|---|---|---|---|---|
| [M1](#m1-…) | YYYY-MM-DD | 🤔 wrong assumption | | 🧪 a test | ✅ fixed `abc1234` |

**Types:** 🐛 bug · 🤔 wrong assumption · 🕳️ dead end · 🧪 missing test · ⚙️ setup · 🏗️ design flaw · 📚 misunderstood library · 📝 wrong claim in the chronicle · 🔁 process
**Found by:** 🧪 a test · 👀 a review · 💥 a crash · 🙋 me · 👤 a user · 📊 a number that didn't add up · 🤖 Claude

## 🔁 Patterns
*Mistakes that keep coming back, and the habit that prevents each one.*

| Pattern | Problems | The habit |
|---|---|---|

---

## M1: <short name>
> *🤔 wrong assumption · found YYYY-MM-DD in [📖 chapter NN](04-story/NN-….md) · found by 🧪 a test · ✅ fixed in `abc1234`*

- 👀 **What I saw:** the symptom, with the exact error or output.
- ⚠️ **Why it matters:** what would have gone wrong for a user.
- 🤔 **What I believed, and why it looked right:**
- 🔍 **How I found out:**
- 🕳️ **Why it slipped through:** why the tests or checks I had didn't catch it.
- 🎯 **Root cause:**
- 🔧 **The fix:** a before/after table (T17).
- 🧪 **Proof:** the test or script that fails before and passes after, with both outputs.
- 🛡️ **Guarded by:** `<test name>`, so nobody "simplifies" the code back into the bug.

> [!TIP]
> 💡 **Lesson:** <one sentence I can reuse in other projects> · 🔗 Learn more: [concept NN](05-concepts/NN-….md)
````

## T12 · 07-decisions.md

````markdown
<div align="center">

# ⚖️ Decisions

*Every real choice: what forced it, the options, the trade-off I accepted, and who decided.*

</div>

← 📍 [START_HERE](START_HERE.md)

| # | Date | Decision | Status |
|---|---|---|---|
| [D1](#d1-…) | YYYY-MM-DD | <choice> 🙋 | 🔒 locked · ✅ holds · 🔁 replaced by D7 |

*🙋 = I decided it myself. Otherwise Claude proposed it and I accepted.*

---

## D1: <the choice>
> *YYYY-MM-DD · [📖 chapter NN](04-story/NN-….md) · 🙋 my decision (or: proposed by Claude, accepted) · 🔒 locked*

🧭 **Context:** what forced a choice.

| Option | 👍 For | 👎 Against |
|---|---|---|
| A | | |
| B | | |

✅ **I chose** A, **because** … *(source: <commit, note, my answer>, or "reason not recorded")*
⚖️ **The trade-off I accepted:** …
🔁 **Would I choose it again?** *(added later; keep the earlier answers)*
````

## T13 · 08-testing.md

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
| Test | What it checks | Why it matters | Fails when the code is broken? |
|---|---|---|---|
| `test_name` | | | ✅ proven at `abc1234` |

## 🔬 Proof
For each important fix: the test on the old code (❌ with its output) and on the new code (✅).

## 📊 Numbers
Test count, run time, and coverage if measured: see [numbers.md](numbers.md).

## ⚠️ Gaps
What isn't tested, the risk, and what I'd add.
````

## T14 · 09-workflow.md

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

## T15 · 10-on-your-own.md

````markdown
<div align="center">

# 🧗 On my own

*How to keep this project going without Claude.*

</div>

← 📍 [START_HERE](START_HERE.md)

## 🏁 Starting again after a break
What to read, what to run, and how to check everything still works.

## 🔁 A weekly routine

## 🧭 Figuring things out alone
Where to look first (the error, the logs, the tests, the problems file), how to narrow a bug down, and where the official docs are.

## 📋 Recipes
### Add a new <endpoint / page / model / test>
1. <The files to touch, in order, and the command that checks it worked.>

## 📚 What to learn next
````

## T16 · 11-interview-prep.md

````markdown
<div align="center">

# 🗣️ Interview prep

*How to tell this project in 30 seconds, 2 minutes, or 2 hours.*

</div>

← 📍 [START_HERE](START_HERE.md)

> [!NOTE]
> 👀 **Audience:** <interviewers · hackathon judges · a professor · recruiters>

## ⏱️ In 30 seconds
> "…"

## ⏱️ In 2 minutes
## ⏱️ In 10 minutes
The [whole story](04-story/00-the-whole-story.md), or: the architecture diagram → one hard problem → one trade-off → the result, with numbers.

## ⭐ My best stories
### ⭐ <Title> · *<the hardest bug>*
- **Situation:** … **Task:** … **Action:** … **Result:** … *(with a number from [numbers.md](numbers.md))*
- **Likely follow-ups:** <question> → <my answer>
- 📖 Full story: [chapter NN](04-story/NN-….md) · [M3](06-problems-and-mistakes.md#m3-…)

*(3 to 5 stories: the hardest bug · a mistake I made and recovered from · a trade-off · something I measured and improved · feedback I acted on)*

## 🎬 Demo script
*For a live demo or judges: what to show, in what order, and the backup if it breaks.*
| # | Show | Say | If it breaks |
|---|---|---|---|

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
The handful worth memorising, each linking to its row in [numbers.md](numbers.md).

## 🗺️ Topics I can talk about for hours
| Topic | Reread |
|---|---|

## 🔄 What I'd do differently

## 🚩 Traps to avoid
Taking credit for others' work · blaming tools or teammates · inventing numbers · "the AI did it" without being able to explain it · memorised answers with no example.

## 📝 Practice log
*Every "quiz me" and "interview me", and what to practise next.*
| Date | Quiz or mock interview | Weak spot | Better answer now in |
|---|---|---|---|
````

## T17 · Before and after, side by side (and the glossary)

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

**What changed and why:** <what was wrong in the old version, what the new one does differently, and why that fixes it>
````

**📚 glossary.md** is one alphabetical table under a centred title and a navigation bar:

````markdown
| Term | In plain words | Where it shows up |
|---|---|---|
| | | [concept 03](05-concepts/03-….md) · [code tour 02](03-code-tour/02-….md) |
````

## T18 · 05-concepts/details/NN-topic.md

*Depth 3: the full teaching notes for one milestone or day, written while building. Long is fine; condensed is not.*

````markdown
<div align="center">

# 🔬 Details NN: <milestone or day>: <topic>

*Every detail, written while I built <milestone>, step by step.*

</div>

← [Details NN-1](…) · 📍 [START_HERE](../../START_HERE.md) · [Details NN+1](…) →

> [!NOTE]
> **Short version:** 🧠 [concept NN](../NN-….md) · **Code:** 🔎 [tour NN](../../03-code-tour/NN-….md) · 🔬 [walkthrough NN](../../03-code-tour/modules/NN-….md)

## Step <N.M>: <what the step needed>

### <An idea the step uses>
<Plain words first, compared with something I know; every term defined. Then deeper.>

### 🔢 Worked example
<This project's real numbers, step by step.>

### ⚖️ Why this way
<The options, the choice, the trade-off. Link [D…](../../07-decisions.md#d…).>

### 🐛 What went wrong
<What I believed, how I found out, the fix. Link [M…](../../06-problems-and-mistakes.md#m…).>

## Step <N.M+1>: …

---

## 🎓 Test yourself
<details><summary>❓ <…></summary>

<The answer.>
</details>
````

## T19 · 03-code-tour/modules/NN-part.md

*Depth 3: the full walkthrough of one part, every file and function, written while it's built.*

````markdown
<div align="center">

# 🔬 Walkthrough NN: <part>

*Every file and function, in order. Read it next to the real files.*

</div>

← [Walkthrough NN-1](…) · 📍 [START_HERE](../../START_HERE.md) · [Walkthrough NN+1](…) →

> [!NOTE]
> **Overview:** 🔎 [tour NN](../NN-….md) · **Ideas:** 🔬 [details NN](../../05-concepts/details/NN-….md) · **Files:** [`<path>`](../../../<path>) · **Built:** YYYY-MM-DD, commits `abc1234`…

## ▶️ How to run it
```powershell
<command>
```

## 🗺️ The files, and how data moves between them
```
<file_a>: f() --> <file_b>: g() --> output
```

## 🔬 `<path/to/file>`
### `function(<args>)`
- **What it does**, line by line where it matters.
- **Why it's written this way:** the alternative, and when this would break.
- **Guarded by:** `<test name>`.

## ⚖️ Key decisions in this part
| Decision | Why | Entry |
|---|---|---|
| | | [D…](../../07-decisions.md#d…) |

## 🧪 Tests
| Test | Guards against |
|---|---|

## 📊 Results
<From [numbers.md](../../numbers.md), with the date and the command.>

## 🛠️ Try it
1. **Run:** <…>
2. **Change:** <…>
3. **Break on purpose:** <…> Which test fails, and why?
````

## T20 · numbers.md

*The one home for numbers. Other files quote from here.*

````markdown
<div align="center">

# 📊 Numbers

*Every number the chronicle uses: its value, when and how it was measured, and where it's quoted.*

</div>

← 📍 [START_HERE](START_HERE.md)

> [!IMPORTANT]
> **Change a number here first.** Then search the chronicle for the old value and update every reference file that repeats it. History files (devlog, chapters, problems, decisions) keep the numbers of their time.

| # | What | Value | 🧪 measured / 📐 estimated | Date | Command or source | Quoted in |
|---|---|---|---|---|---|---|
| N1 | Tests passing | 45 | 🧪 | YYYY-MM-DD | `pytest -q` | START_HERE badge, [08](08-testing.md) |
| N2 | | | | | | |

## 🕰️ Earlier values
| # | Was | Until | Why it changed |
|---|---|---|---|
| N1 | 38 | YYYY-MM-DD | step 2.3 added 7 tests |
````

## T21 · scripts/check_links.py

*Copy this file exactly at setup. Run it from the project root: `python chronicle/scripts/check_links.py .`*

````python
"""Check every relative link and heading anchor in chronicle/.

Run from the project root:  python chronicle/scripts/check_links.py .
Prints how many links it checked and lists each broken one. Exits with 1 if any is broken.
Anchors follow GitHub's rule: lowercase, emoji and punctuation dropped, spaces become hyphens.
"""
import pathlib
import re
import sys
import unicodedata
import urllib.parse

ROOT = pathlib.Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
CHRON = ROOT / "chronicle"
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")


def outside_code(text):
    """The lines of a Markdown file that aren't inside a fenced code block."""
    lines, fence = [], None
    for line in text.splitlines():
        m = FENCE.match(line)
        if m:
            marker = m.group(1)
            if fence is None:
                fence = marker
            elif marker[0] == fence[0] and len(marker) >= len(fence):
                fence = None
            continue
        if fence is None:
            lines.append(line)
    return lines


def slug(heading):
    """The anchor GitHub gives a heading (the github-slugger rule)."""
    heading = re.sub(r"<[^>]+>", "", heading)                 # inline HTML
    heading = re.sub(r"\[([^\]]*)\]\([^)]*\)", r"\1", heading)  # a link counts as its text
    heading = heading.replace("`", "").replace("*", "")
    kept = []
    for ch in heading.lower():
        kind = unicodedata.category(ch)
        if ch in " -" or kind[0] in "LMN" or kind == "Pc":    # letters, marks, numbers, _
            kept.append(ch)
    return "".join(kept).replace(" ", "-")


def anchors(path):
    found, seen = set(), {}
    for line in outside_code(path.read_text(encoding="utf-8")):
        m = re.match(r"^#{1,6}\s+(.*?)\s*#*\s*$", line)
        if m:
            s = slug(m.group(1))
            n = seen.get(s, 0)
            seen[s] = n + 1
            found.add(s if n == 0 else f"{s}-{n}")   # repeated headings get -1, -2...
    return found


cache, broken, total = {}, [], 0
for md in sorted(CHRON.rglob("*.md")):
    for line in outside_code(md.read_text(encoding="utf-8")):
        line = re.sub(r"`[^`]*`", "", line)                  # skip inline code
        for m in re.finditer(r"\]\(([^)\s]+)\)", line):
            target = m.group(1)
            if re.match(r"^[a-zA-Z][a-zA-Z0-9+.-]*:", target):   # http:, mailto: ...
                continue
            total += 1
            file_part, _, frag = target.partition("#")
            dest = md if not file_part else (md.parent / urllib.parse.unquote(file_part)).resolve()
            where = md.relative_to(ROOT).as_posix()
            if not dest.exists():
                broken.append(f"{where}: missing file -> {target}")
            elif frag and dest.suffix == ".md":
                if dest not in cache:
                    cache[dest] = anchors(dest)
                if urllib.parse.unquote(frag) not in cache[dest]:
                    broken.append(f"{where}: missing anchor -> {target}")

print(f"{total} relative links checked, {len(broken)} broken")
for item in broken:
    print("  " + item)
sys.exit(1 if broken else 0)
````

## T22 · README.md index for images/ and archive/

````markdown
<div align="center">

# 🖼️ Images

*Screenshots and pictures, by milestone or day. Each note that uses one links to it.*

</div>

📍 [START_HERE](../START_HERE.md)

| Folder | Files | What's in it | Explained in |
|---|---|---|---|
| [`<day-or-milestone>/`](<day-or-milestone>/) | N | <what the pictures show> | [walkthrough NN](../03-code-tour/modules/NN-….md) |
````

For `archive/README.md`, the same shape with the columns **File · What it was · Replaced by**, and a note saying when and why it was archived.

---

## 🆕 What changed in v2.1

*Found while setting up the chronicle for a project that already had a `learn/` notes folder and 27 commits.*

| Change | Why |
|---|---|
| **Three depths** (section 1): `05-concepts/details/` and `03-code-tour/modules/` hold everything, written while building | Notes written live were far longer than one file per concept allows. The chronicle had nowhere for them, so the detail lived outside it. |
| **Existing notes:** asked about at setup (question 9), with a safe merge procedure | "Don't move them, ask later" left two folders doing one job, and the reason was buried at the end of a report. |
| **Surprises first** in every report (section 2, rule 7) | Same reason: something that looks wrong must be explained up front. |
| **`scripts/check_links.py`** in every project, run after every change | 12 links broke on emoji and `+` anchors, and the checklist had no way to check them. |
| **`numbers.md`**, one home for numbers | The same counts were repeated in many files, so every change was a hunt and some copies went stale. |
| **Check every name against the code** (section 2, rule 5) | "Run every snippet" didn't catch a wrong method name or signature written in a sentence. |
| **A file becomes history once I've seen it** (section 6) | It wasn't clear whether a draft written minutes ago could be fixed directly. |
| **Templates moved to `CHRONICLE-TEMPLATES.md`** | They were about 40% of this file, loaded into every session though only needed when a file is created. |
| **One folder to copy: `CHRONICLE-KIT/`**, with step-by-step `setupInstruction.txt` | Two loose files in every project root were easy to copy one without the other, and there were no written steps for upgrading a project that had an older copy. Not named `CHRONICLE/`, because on Windows and macOS that is the same folder as `chronicle/`. |
| START_HERE gets a **folder map, the three depths and reading routes with times** | So anyone can start there and know what to read in what order. |
| Decisions record **who decided**; quizzes and mock interviews share one **practice log** in `11` | Both were done ad hoc before. |

---

<div align="center">

📐 **CHRONICLE templates** v2.1 · *used by [`CHRONICLE.md`](CHRONICLE.md)*

</div>
