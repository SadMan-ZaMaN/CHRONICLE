# 🛠️ CHRONICLE setup

*Instructions for Claude. Read this only to set up a chronicle, merge old notes, or upgrade. The rules are in `CHRONICLE.md`.*

## Step 1. Ask me, all in one message

1. 🎯 What is the project, who is it for, and why am I building it?
2. 👀 Who will I explain it to: interviewers, judges, a professor, recruiters, only me?
3. ⏳ What's the deadline, how many hours a week do I have, and what does "done" mean?
4. 🌱 What in this stack is new to me?
5. 💸 Free tools only, or can we pay for services?
6. 🚦 What's done, in progress and next? *Existing project:* what was hardest, and which decisions did I make and why?
7. 🔒 Commit the chronicle to git (good for a portfolio) or keep it on this computer only?
8. 👥 Is anyone else working on it?
9. 🎚️ **Light** (recommended) or **Full**? Full also keeps a tour and a depth-3 file for every part. It takes far more reading than most projects need.
10. 🗂️ *Only if there are notes already* (name what you found): **merge** them, **archive** them as they are, or **leave** them and link to them?

Write the answers into the Settings table of this project's `CHRONICLE.md`.

## Step 2. Hook it in

- Add `@CHRONICLE-KIT/CHRONICLE.md` to the project's `CLAUDE.md` (create the file if needed). If `CLAUDE.md` is shared with others and the chronicle is private, ask first.
- Never name the kit folder `chronicle`: on Windows and macOS that's the same folder as the notes.

## Step 3. Git

- **Committed:** ordinary files that I commit myself.
- **Local only:** add `chronicle/` and `CHRONICLE-KIT/` (and `CLAUDE.md`, if that line is all it holds) to `.git/info/exclude`, not `.gitignore`, which is itself committed. Check with `git check-ignore -v <path>`.

## Step 4. Create the files

**Always:** copy `check_chronicle.py` to `chronicle/scripts/` (copy the file, don't retype it). Create `START_HERE.md`, `roadmap.md`, `devlog.md`, `practice.md` and `01-the-project.md`.

**New project:** plan the first phase with me in the roadmap. Other files come when they're needed.

**Existing project:** read the README, main code, config, tests and `git log --reverse --stat`. Then write, in this order, and **stop after the first three so I can read them**:
1. `02-architecture.md` and `03-code-tour/00-repo-tour.md`;
2. `06` and `07`, from the history and my answers: only what I'd be asked about;
3. `04-story/00-the-whole-story.md`, then a chapter per finished phase;
4. tours and concepts, one at a time, starting with what I find hardest to explain.

Mark rebuilt files `> [!NOTE] Reconstructed from git history on YYYY-MM-DD`. Every reason names its source (a commit, a note, my answer). Otherwise write *(reason not recorded)* and ask me.

## Step 5. Show me

Surprises first, then what you created, the checker's result and the open questions. Finish with the first two 🎓 questions.

---

## 🗂️ Merging or archiving old notes

1. **Back up** the old notes and `chronicle/` outside the project.
2. **Plan** where each file goes and show me: long teaching notes to `05-concepts/details/`, code walkthroughs to `03-code-tour/modules/`, pictures to `images/`, replaced plans and logs to `archive/`.
3. **Move with a script** that also rewrites links and mentions of the old path. Dry run first; list what it can't map.
4. Carry the problems, decisions and measured numbers into `06`, `07` and `numbers.md`, linking back.
5. **Prove nothing was lost:** file and word counts against the backup, and 0 broken links. Put both in the devlog.
6. List code comments that point to the old folder, for me to fix or approve.

Archiving is steps 1, 3 and 5, with everything going to `archive/`.

---

## ⬆️ Upgrading

Compare the project's old `CHRONICLE.md` with this kit and show me anything I changed there, such as Settings. Carry my changes over. Replace files only when I say so.

**From v2.2 to v2.3:**
1. Nothing to move. From now on, record method and theory choices in `07` too, and end new chapters and concepts with the choices box (T23).
2. For existing chapters and concepts: add the box when the file is next touched, or all at once if I ask. List the method choices the notes explain but `07` doesn't have, and write those entries first. **Don't rewrite the old notes**; only add the box.

**From v2.0 or v2.1 to v2.2:**
1. Copy `check_chronicle.py` to the chronicle's `scripts/`. It replaces `check_links.py`. If the notes folder has another name, pass it: `check_chronicle.py learn`.
2. Create `practice.md` (template T21). Move rows from the old mock-interview or practice log in `11` into it.
3. **Don't rewrite or shorten the old notes.** The limits apply to new ones.
4. Write the missing chapters first, shortest useful version, starting with the phase I'm most likely to be asked about. Ask me to tell each one before you write it.
5. Turn any pile of "do I agree with Claude's …?" questions into one quick session: one decision at a time, the trade-off in two lines, my yes or no recorded in `07`.
6. Quiz me on the five topics an interviewer would ask first.
