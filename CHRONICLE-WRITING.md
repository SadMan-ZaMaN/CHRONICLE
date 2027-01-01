# ✍️ CHRONICLE writing guide

*Instructions for Claude. Read this before the first note you write in a session. Limits are in `CHRONICLE.md` section 4.*

## 📖 The story (chapters, the whole story, problem entries)

- First person, the way I'd tell it: *"I did X, because Y."* Mostly prose. Short sentences.
- Only say "I thought" or "I chose" for what I said or did. Otherwise: "Claude suggested X, and I agreed."
- Chapter beats: where things stood → the options and why this one → building it → what went wrong (why the first idea looked right, how we found out, why the checks missed it) → the fix → the proof → the lesson. Skip beats that have nothing real in them.
- **One chapter, one or two good stories.** Link the smaller problems instead of retelling them.
- Keep wrong turns in. Don't invent any.

## ⚖️ Choices ("why this, not that")

- **Method and theory choices are decisions too**: which filter, which statistical test, which metric, which model, how the data was split, what counts as an outlier. Record them in `07` like tool choices. These are the "why this and not that?" questions a professor or interviewer asks first.
- **End every chapter and concept with the choices box (T23)**: one line per choice the file covered, each linking its `D` entry. I read chapter by chapter, so the reasons must appear where the method is learned, not only in `07`.
- If a box line has no `D` entry, the decision is missing: write it first.

## 🧠 Concepts

One sentence → the problem it solves here → plain words, compared with something I know → **a worked example with this project's numbers** → how this project uses it → when it would break, and the alternative → two or three self-test questions → sources.

Don't write a textbook. If the official docs explain the rest well, link them.

## 🔎 Code tours

- Read next to the real files: link them. Start with a small diagram of the data flow.
- Cover the functions that matter and **why** they're written that way. Skip the obvious ones.
- Name the tests that protect the part, and end with one thing to run, one to change and one to **break on purpose**.

## 🔬 Depth 3 (only when I ask, or in Full)

`05-concepts/details/` holds full teaching notes; `03-code-tour/modules/` covers every function. No length limit. Each links up to its short version.

## 💻 Code, numbers and facts

- Snippets of 20 lines at most, with the file path and the commit or date. Run them first.
- Changed code: before and after side by side (T17), then two sentences on what was wrong and why the new version fixes it.
- Show real output. Long output goes in a `<details>` block.
- Dates as `YYYY-MM-DD`. Every number comes from a run or a file; mark it measured or estimated.
- Outside facts need a link to the primary source and the date you checked it. Otherwise mark them *unverified*.
- Look at every picture before using it.

## 🎨 Style

- A title with its emoji, one italic line saying what the file is, then a link back to 📍 START_HERE.
- The emoji legend is at the top of `CHRONICLE-TEMPLATES.md`. At most one per heading.
- Callouts: `[!NOTE]` context and later corrections · `[!TIP]` lessons · `[!IMPORTANT]` the one key idea · `[!WARNING]` pitfalls. One or two per file.
- Status: ✅ written · 🎓 owned · 🔄 partly written · ⏳ not yet · 🔧 open problem · 🔁 replaced · 🔒 locked.
- Link to headings that start with an ID (`## M3: …`, `## D2: …`): emoji in headings make anchors hard to get right. The checker catches mistakes, including wrong upper/lower case.
- Decoration helps me scan. It never replaces a clear sentence.
