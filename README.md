# 📜 CHRONICLE

*A kit for [Claude Code](https://claude.com/claude-code) that turns any project into notes you can learn from: the story, the code, the mistakes, and why each choice was made.*

`v2.1`

## Why

I build projects with an AI assistant. At the end, I still have to explain them myself: to an
interviewer, a professor or a judge. Notes written for me are worth nothing if I never read them,
so CHRONICLE also makes Claude teach me as we go.

With CHRONICLE in a project, Claude:
- explains each new idea before building with it;
- keeps a `chronicle/` folder with the project's story, how it's built, every problem (what I
  believed, how I found out, the fix), the decisions with their reasons, and the concepts it needed;
- writes it while the work happens, not at the end.

## How to use it

1. Download this repository and put its files in a folder called **`CHRONICLE-KIT`** in your
   project's root folder. Keep that name. Don't call it `chronicle`: that's where the notes go,
   and Windows and macOS treat the two names as the same folder.
2. Open Claude Code in the project and say:
   **"Read CHRONICLE-KIT/CHRONICLE.md and set up the chronicle."**
3. Answer its questions (they come in one message). Claude links the rules from the project's
   `CLAUDE.md`, so every later session follows them by itself.
4. From then on, just work. The commands ("plan it", "go", "quiz me", ...) are in the table
   **Things I can say** at the top of `CHRONICLE.md`.

More detail, including upgrading an older chronicle: `setupInstruction.txt`.

## What's in this repository

| File | What it is |
|---|---|
| `CHRONICLE.md` | the rules; Claude loads them in every session |
| `CHRONICLE-TEMPLATES.md` | the templates for each kind of note, read one at a time |
| `setupInstruction.txt` | setup steps, for you |

You need Claude Code. Python 3 for the link checker.

## Versions

Most versions grew out of using the previous one on a real project. Dates are when the version was written; each one was uploaded here later as its own commit.

| Version | Date | What changed |
|---|---|---|
| v2.1 | 2026-12-13 | Becomes a `CHRONICLE-KIT` folder, with the templates in their own file. Three depths of notes, a safe way to merge old notes, surprises first in reports, a link checker and `numbers.md`. |
| v2.0 | 2026-12-11 | Claude teaches each idea before building with it, plans the work with me in a roadmap of phases and steps ("plan it", "go"), and ends every piece of work with a short report. |
| v1.0 | 2026-12-11 | The first version: one file. Claude records, in the order it happened, what was built and how, every mistake and the reasoning behind it, and each concept the project needed. |

## How it was made

I designed CHRONICLE and wrote it together with Claude Code (Anthropic's AI assistant), then changed it whenever using it on a real project showed a weakness.

## Licence

MIT: see [`LICENSE`](LICENSE). Use it, change it, share it; keep the licence notice.
