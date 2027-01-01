<div align="center">

# 📐 CHRONICLE templates

*The file templates for [`CHRONICLE.md`](CHRONICLE.md). Claude reads only the one template it needs: search for its `## T…` heading.*

`v2.3` · keep this file in the same folder as `CHRONICLE.md` (`CHRONICLE-KIT/`)

</div>

---

Each template shows the structure and the decoration. Fill in the parts in `<…>` and drop the sections that don't apply. In particular, drop every 🔬 link and section unless that depth-3 file exists. Length limits are in `CHRONICLE.md` section 4. Links from a subfolder to project files go up two levels (`../../src/…`), and from `03-code-tour/modules/` or `05-concepts/details/` up three (`../../../src/…`).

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
| [T10](#t10--05-conceptsnn-conceptmd) | 🧠 a concept | [T21](#t21--practicemd) | 🎓 `practice.md` |
| [T11](#t11--06-problems-and-mistakesmd) | 🐛 problems | [T22](#t22--readmemd-index-for-images-and-archive) | 🖼️🗄️ folder index |
| | | [T23](#t23--the-choices-box-at-the-end-of-a-chapter-or-concept) | ⚖️ choices box |

Also here: the [🎨 style reference](#-style-reference) (emoji legend and callouts) and [🆕 what changed](#-what-changed).

---

## 🎨 Style reference

*The emoji legend and the callout boxes that [`CHRONICLE-WRITING.md`](CHRONICLE-WRITING.md) refers to.*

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
| 🔬 | every detail (depth 3) | 🗄️ | the archive | 🎓 | owned: I can explain it |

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
# 📍 <Project name>

**<One line: what it does, for whom>**

## 🧭 At a glance
| | |
|---|---|
| 🚦 **Now** | <the roadmap's Now line> *(YYYY-MM-DD)* |
| 👀 **For** | who I'll explain it to |
| 🧰 **Stack** | |
| 📦 **Repo / demo** | |
| 🎓 **I can explain** | N of M topics ([practice](practice.md)) |

**In one paragraph:** the problem → what I built → how it works → where it stands.

## 🚦 Where to start
| If you have | Read |
|---|---|
| ⏱️ 10 minutes | [The whole story](04-story/00-the-whole-story.md) |
| 🗣️ An interview coming | [Interview prep](11-interview-prep.md), then what's due in [practice](practice.md) |
| 🔎 The code open | [Architecture](02-architecture.md) → [repo tour](03-code-tour/00-repo-tour.md) |
| ❓ One question | [Problems](06-problems-and-mistakes.md) · [decisions](07-decisions.md) · [devlog](devlog.md) |

## 🛤️ Learning path
*✅ written by Claude · 🎓 I explained it without notes. Only 🎓 counts.*

| Phase | Read | ✅ | 🎓 |
|---|---|---|---|
| Big picture | [project](01-the-project.md) · [architecture](02-architecture.md) | ✅ | |
| 1 · <name> | [chapter](04-story/01-….md) · [concept](05-concepts/01-….md) · [tour](03-code-tour/01-….md) | ⏳ | |

## 💡 Top lessons
1. <lesson> → [M3](06-problems-and-mistakes.md#m3-…)

## ❓ Open questions for me
- [ ] <At most five. More than that: ask me in the chat.>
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
- [ ] 📖 **Chapter written and I've been quizzed on it** (the phase isn't ✅ until this is ticked)

## 🔄 Re-plans
| Date | What changed in the plan | Why |
|---|---|---|
````

## T3 · devlog.md

*One entry per session, newest at the bottom, 150 words at most. Drop the lines that have nothing in them.*

````markdown
# 📒 Devlog
*Dated notes from every session, written while the work happened. Chapters are written from these.*

← 📍 [START_HERE](START_HERE.md)

---

## 📅 YYYY-MM-DD · <the session's goal>
- 🎯 **Goal:** what I set out to do (roadmap step 2.2)
- 🛠️ **Done:** what changed (commits `abc1234`)
- 🤔 **Why I went this way:** what I expected, and what surprised me
- ✅ **Verified:** what was checked, and how (the command, the test, the screenshot); links: N checked, 0 broken
- 🐛 **Problems:** [M3](06-problems-and-mistakes.md#m3-…) 🔧 open · [M2](…) ✅ fixed
- ⚖️ **Decisions:** [D4](07-decisions.md#d4-…)
- 🎓 **Practised:** [cache keys](practice.md) 🟡 → 🟢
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
| Check the chronicle's links | `python chronicle/scripts/check_chronicle.py` |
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

## ⚖️ Choices in this chapter
<The T23 box: one line per choice made in this chapter, each linking its D entry.>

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

## ⚖️ Choices in this concept
<The T23 box: why this method and not the alternatives, one line each, linking D entries.>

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

## 🎓 Practice
What I can and can't explain yet: [practice.md](practice.md).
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

*Depth 3: the full teaching notes for one milestone. **Only when I ask, or in Full size.***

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

*Depth 3: the full walkthrough of one part, every file and function. **Only when I ask, or in Full size.***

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

*The home for any measured number that's quoted in more than one place. Skip this file until there are some.*

````markdown
<div align="center">

# 📊 Numbers

*The numbers I quote: their value, when and how they were measured, and where they're quoted.*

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

## T21 · practice.md

*The only file that measures whether the chronicle works. The checker reads this table, so keep these columns, in this order.*

````markdown
# 🎓 Practice

*What I can explain without notes, what I can't yet, and what's due. Only my own answers go in here.*

← 📍 [START_HERE](START_HERE.md)

🔴 couldn't explain (ask next session) · 🟡 partly (3 days) · 🟢 clear (14 days) · ⏭️ skipped (next session) · 🎓 owned: two 🟢 in a row

| Topic | Question | Last | Due | Result | What I missed | Read again |
|---|---|---|---|---|---|---|
| Cache keys | Why hash the query and not store it? | YYYY-MM-DD | YYYY-MM-DD | 🟡 | what happens on a collision | [concept 06](05-concepts/06-….md) |

## 🗣️ Mock interviews
| Date | Audience | Went well | Practise next |
|---|---|---|---|

## 💬 My best explanations
*My own words, kept because they were clear.*
> "…" *(YYYY-MM-DD, on cache keys)*
````

One row per topic: update it, don't add a second one. 🎓 rows have `-` as their due date.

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

## T23 · The choices box at the end of a chapter or concept

*A recap of every choice the file covered, one line each, so I can revise "why this and not that" in the order I read. It goes near the end of every chapter (T9) and concept (T10), and of a code tour (T7) if the tour made real choices.*

Rules:
- **One line per choice:** what we chose, what we didn't, and the reason in plain words. A number if there is one.
- **Every line links its `D` entry** in `07-decisions.md`, where the options and the trade-off are written out. If a choice has no `D` entry yet, write the entry first: the box never holds a reason that exists nowhere else.
- **Method and theory choices count:** which filter, test, metric, model or data split, not only tools and libraries.
- 3 to 8 lines. More means the file covers too much.
- In a chapter about a phase, the same decision may appear in several chapters. Link the same `D` entry each time; don't copy the reasoning.

````markdown
## ⚖️ Choices in this chapter

*Cover the reasons and say them out loud first. The full answers, with the options and trade-offs, are in ⚖️ [decisions](../07-decisions.md).*

- **<What we chose>, not <the alternative>**: <the reason, in one plain line, with a number if there is one>. → [D4](../07-decisions.md#d4-…)
- **<…>, not <…>**: <…>. → [D9](../07-decisions.md#d9-…)
````

Example, from a project that measured braking points in sampled speed data:

```markdown
- **Find events on the raw samples, not on a smoothed curve**: smoothing moved the braking point by 14–36 m. → [D3](../07-decisions.md#d3-…)
- **One offset per corner, not stretching laps to match (DTW)**: stretching would erase the very differences being measured. → [D7](../07-decisions.md#d7-…)
```

---

## 🆕 What changed

### v2.3 (2026-12-24)
*From a project whose study notes had every reason in one long "why this, not that" file, but no chapter showed its own choices, so reading chapter by chapter never met them.*

| Change | Why |
|---|---|
| **The ⚖️ choices box (T23)** near the end of every chapter and concept | Reasons are best revised where the method is learned, one line each, linking the full decision. |
| **Method and theory choices are decisions too** (writing guide, `CHRONICLE.md` routine) | Otherwise only tools and libraries get recorded, and the questions a professor asks ("why this filter, this test?") have no answer in the notes. |
| **`PROMPT-FOR-NEW-PROJECTS.md`** in the kit | My working rules for any project (how to teach me, honesty, git, privacy), to paste into a project's `CLAUDE.md`. |

### v2.2 (2026-12-20)
*From looking at a real project after about two weeks on v2.0: 137,793 words of notes (15 hours of reading), 0 chapters, 0 of 45 learning steps ticked, an empty mock-interview log and 11 unanswered "do I agree with Claude's choice?" questions.*

| Change | Why |
|---|---|
| **`practice.md`, two questions after every step**, and 🎓 owned kept apart from ✅ written | Claude wrote everything and nothing checked whether I'd learned it. |
| **A phase isn't done until its chapter exists**, and I tell the story first | Chapters waited for a "milestone" nobody declared, so the main output was never written. |
| **Length limits, and a Light size.** Depth 3 only on request | v2.1 made depth 3 compulsory for every part: more to read, when the reading wasn't happening. |
| **Decisions asked before building**, not left as open questions | They piled up unanswered. |
| **Rules split up:** setup and writing guides have their own files | Every session loaded setup steps it would never use. |
| **`check_chronicle.py`** replaces `check_links.py`, as a real file to copy | The old one crashed when a broken link contained a character such as `→`, reported "0 broken" for a missing folder, and missed wrong upper/lower case, `<spaced links>`, links with titles, and HTML images. It also couldn't show neglect. |
| **`numbers.md` only for numbers quoted more than once** | A row for every number was bookkeeping. |
| Wording like "thinking at the time" replaced | It may have triggered a safety filter as a request for Claude's hidden reasoning. That cause is a guess, not confirmed. |

### v2.1 (2026-12-13)
Three depths of notes, a safe way to merge old notes, surprises first in reports, a link checker, `numbers.md`, templates in their own file, and the `CHRONICLE-KIT/` folder.

---

<div align="center">

📐 **CHRONICLE templates** v2.3 · *used by [`CHRONICLE.md`](CHRONICLE.md)*

</div>
