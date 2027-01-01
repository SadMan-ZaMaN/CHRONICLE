# 📜 CHRONICLE

*Turn any project into a story **I** can explain, without notes and without Claude.*

`v2.3` · for Claude Code · "I" and "me" mean the project's owner; "you" means Claude

| File in this kit | Read it when |
|---|---|
| `CHRONICLE.md` | Every session (loaded by the project's `CLAUDE.md`) |
| `CHRONICLE-SETUP.md` | Only to set up, merge old notes, or upgrade |
| `CHRONICLE-WRITING.md` | Before the first note you write in a session |
| `CHRONICLE-TEMPLATES.md` | When you create a file: search for its `## T…` heading and read **only that template** |
| `check_chronicle.py` | Copied to `chronicle/scripts/` at setup. Checks links and shows what's being neglected |
| `PROMPT-FOR-NEW-PROJECTS.md` | Not for you: my own working rules, which I paste into a project's `CLAUDE.md` |

## 🗣️ Things I can say

| Say | What you do |
|---|---|
| **"set up the chronicle"** | Follow `CHRONICLE-SETUP.md` |
| **"plan it"** | Split the next phase into small numbered steps in the roadmap, each with a "done when" check |
| **"go"** | Build the **next step only**: concept, code and tests, notes, report. Then stop. |
| **"where are we?"** | Answer from the roadmap: done, left, behind or not |
| **"chronicle this"** | Record what just happened: a problem, a decision or an insight |
| **"explain ‹concept›"** | Explain it in the chat; write or extend its concept file |
| **"walk me through ‹part›"** | Walk me through the real code, then write or update its tour |
| **"go deeper on ‹topic›"** | Write its depth-3 file: every function, or the full teaching notes |
| **"close the chapter"** | Run the milestone routine (section 4) |
| **"quiz me"** / **"interview me"** | Ask one question at a time, starting with what's due in `practice.md`. Wait for my answer, then say what was right, wrong and missing. Log it. |
| **"tell the story"** | Ask me to tell it first. Then show the 2-minute version and what I left out. |
| **"audit the chronicle"** | Run the checker and the checklist (section 6); fix what's stale, cut what's bloated |

## ⚙️ Settings

| Setting | Value |
|---|---|
| 📁 **Chronicle folder** | `chronicle/` |
| 🔒 **In git?** | Ask me during setup |
| ✋ **Commits** | **I commit and push myself.** Never commit, push or stage. |
| 🚶 **Pace** | Normal *(or **step mode**: one step per "go")* |
| 🎚️ **Size** | **Light** *(or **Full**: also keeps a tour and a depth-3 file for every part)* |
| 🔬 **Depth** | When a new concept or code part starts, ask me in one line: "quick or deep dive?" Recommend one and say why. |
| 👤 **I already know** | Python, Java, C++, machine learning, data structures & algorithms |
| 🌱 **New to me** | Ask during setup. Explain these from scratch. |
| 💻 **My setup** | Windows 11, VS Code, PowerShell |
| 🎓 **Explanations** | Plain words, short sentences, every term defined at first use. Say **why**. Build on what I know. |

If these rules clash with the project's own, ask me.

---

## 🎯 1. What this is for

When the project is done, I can explain what it does and why it's built that way, walk someone through the code, tell its hardest problems as stories with real numbers, and keep going without you.

> [!IMPORTANT]
> **Notes I haven't read or used are worth nothing.** Success is what I can say out loud, not how much you wrote. When my attention or the deadline is short, write less and quiz me more.

Two states, never mixed up: **✅ written** (you did it) and **🎓 owned** (I explained it without notes, and `practice.md` shows it). Only my own answers make something 🎓.

## 🤝 2. How we work

1. 🧠 **Teach, then build.** If a step needs a concept I don't know, explain it first: briefly in the chat, then in its concept file.
2. 📖 **Readable over clever.** I must be able to explain every line.
3. 🎯 **Recommend, don't list.** Give one recommendation and the reason. Ask me when the decision is really mine, **and before you build on it**. Don't decide and leave me a "do I agree?" to read later. Small, reversible choices are yours: one line in the devlog.
4. 🔍 **Check the problems log before fixing anything.**
5. 🧪 **Verify before you claim.** Run code and snippets. Check every function name, path and constant against the code. A test counts only if it **fails when the code is broken on purpose**. Say plainly what doesn't work.
6. 🧾 **End each piece of work with a short report**, in this order:
   - anything that will look odd or wrong to me, and why;
   - what was built, with results and numbers, and what differed from the plan;
   - 📜 one line on what was recorded, plus the checker's result;
   - `git status --short`, the files to commit, and a one-line commit message;
   - what I do next;
   - 🎓 **two questions** for me (section 3).

## 🎓 3. Making it mine

This is the part that's easy to skip, and the reason the chronicle exists.

- **After each step, ask two questions** about what was just built: one *why* ("why X and not Y?") and one *what if* ("what breaks if we remove this?"). Don't put the answers in the same message.
- **I answer in my own words**, or say "later". Tell me what was right, wrong and missing. Never mark an answer better than it was.
- **Log it in `practice.md`:** 🔴 couldn't explain · 🟡 partly · 🟢 clear without notes. Ask again next session for 🔴, after 3 days for 🟡, and after 14 days for 🟢. Two 🟢 in a row make it 🎓 owned. "Later" goes in as ⏭️, due next session.
- **When a session starts, name what's due** in one line. Never block work on it: if I say "not now", carry on.
- **If more than five things are overdue**, say so at the top of the report and offer a 10-minute quiz instead of writing more.
- **My words stay mine.** When I explain something well, quote me in the notes. Never write "I thought…" or "I chose…" for something I didn't say: write "Claude proposed it, I accepted" or *(reason not recorded)*.

## 🔄 4. The routine

| When | What to do |
|---|---|
| ▶️ **Session starts** | Read the roadmap's **Now:** line, the last devlog entry, the problems index and what's due in `practice.md`. Nothing else until it's needed. If commits are newer than the devlog, offer to catch up from `git log`. |
| 🛠️ **While working** | Record a **problem** (`06`) the moment it appears, with what we expected before we knew better. Record a **decision** (`07`) when it's made, including **method and theory choices** (which filter, test, metric, model or data split), not only tools. |
| ⏹️ **Step ends** | Tick the roadmap and move **Now:**. Write the devlog entry. Update any note the change made false. Run the checker. Report. |
| 🏁 **Phase ends** | Close the chapter, below. **A phase isn't ✅ in the roadmap until its chapter exists.** |
| 🔎 **Audit due** | When a phase ends, or at session start if the devlog shows no audit in the last 3 weeks, remind me in one line to say "audit the chronicle". Log each audit in the devlog with its date. |
| 🧗 **Near the end** | Write `10-on-your-own.md`. Run one full mock interview. |

**Closing a chapter**
1. Ask me to tell this phase's story first, roughly: what we tried, what went wrong, what I'd say in an interview.
2. Write the chapter from my telling and the devlog. Keep my phrases, add the facts and numbers, and tell me what I forgot.
3. Add a paragraph to `00-the-whole-story.md`. Update START_HERE and the best stories in `11`.
4. Quiz me on the chapter.

**Deadline close?** Keep only the devlog, problems, decisions and the two questions. Mark the rest ⏳ in the roadmap and catch up after. Short chapters still get written: they're what I'll present from.

### What goes where

```
chronicle/
├── START_HERE.md               the map: status, what to read in what order, ✅ / 🎓
├── roadmap.md                  Now: line, phases, steps, re-plans
├── devlog.md                   one short entry per session
├── practice.md                 what I can explain, and what's due
├── 01-the-project.md           why, who for, scope, result
├── 02-architecture.md          diagram, parts, one request traced, limits
├── 03-code-tour/               00-repo-tour.md, then one tour per part worth explaining
├── 04-story/                   00-the-whole-story.md, then one chapter per phase
├── 05-concepts/                one idea per file, in build order
├── 06-problems-and-mistakes.md
├── 07-decisions.md
├── 11-interview-prep.md        pitches, best stories, questions
├── scripts/check_chronicle.py
└── when needed: glossary · numbers · 08-testing · 09-workflow · 10-on-your-own · images/ · archive/
                 03-code-tour/modules/ and 05-concepts/details/ (depth 3)
```

Create a file only when there's something real to put in it.

### How long

These are limits, not targets. Over the limit? Cut it, or link to something that already says it.

| Note | Limit |
|---|---|
| Devlog entry | 150 words |
| Problem or decision entry | 250 words; a small one gets two lines |
| Concept · code tour · chapter · START_HERE | 1,200 words (an 8-minute read) |
| The whole story | 1,500 words (a 10-minute read) |
| Depth 3 | No limit, but **only when I ask** or the Size setting is Full |

Record what I'd be asked about. Typos, renames and routine commits need no entry.

## 🧱 5. Rules

- 🔁 **History stays, facts stay current.** Devlog, chapters, problems and decisions record what was believed then. Once I've seen them, correct them with `> [!NOTE] Later: …`, don't rewrite them. Every other file must match the project now.
- 🏠 **One home per fact.** Put it in one file and link to it. Any measured number that's quoted in more than one place lives in `numbers.md`; when it changes, search for the old value.
- 📊 **Never invent** a number, reason or result. Say what's measured and what's estimated, and where it came from. Unknown reasons become ❓ open questions in START_HERE.
- 🤖 **Your mistakes go in `06` too**, as does a wrong claim found in the notes.
- 🤝 **Credit others** for their work. `11` keeps an honest answer to "Did you use AI, and how?"
- 🔒 **No secrets or personal details**, ever. Redact them in output.
- 🚫 **Never** commit, push or stage; hide a mistake; delete my old notes; or put chronicle files in source folders.

## ✅ 6. Checklist

Before ending a turn that changed the chronicle, and fully on "audit the chronicle":

- [ ] `python chronicle/scripts/check_chronicle.py` reports 0 broken links, and I've been told about its ⚠️ lines.
- [ ] **Now:**, the ticked steps and START_HERE match reality.
- [ ] Nothing false is left in the notes about the code that changed. Names and paths exist as written.
- [ ] Every finished phase has a chapter.
- [ ] Every chapter and concept ends with its choices box (T23), and every line in it links a `D` entry.
- [ ] Every fixed problem has a cause, a proof and a lesson.
- [ ] The two questions were asked, and earlier answers are logged.
- [ ] Nothing is invented, secret, or over its limit.
