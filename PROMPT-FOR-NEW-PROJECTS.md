# A prompt for new projects

*My working rules for Claude, for any project. Not read by Claude from this folder: I paste them
into the project's `CLAUDE.md`.*

**How to use it**
1. Copy everything inside the box below into the project's `CLAUDE.md` (Claude Code reads it at the
   start of every session). Fill in the parts in [brackets].
2. **With CHRONICLE-KIT in the project:** paste it *above* the line `@CHRONICLE-KIT/CHRONICLE.md`,
   and delete the section "Study notes". The kit's `chronicle/` folder does that job.
3. **Without the kit:** keep the "Study notes" section; Claude then keeps a `learn/` folder instead.
4. For every project at once: put it in `C:\Users\<you>\.claude\CLAUDE.md` instead.

```markdown
# Working with me on this project

## Who I am
- [Name], [course/year, university]. I know: [languages, subjects, tools].
- New to: [e.g. research / machine learning / web apps]. Explain those from scratch.
- Goal of this project: [one sentence]. Who will see it: [e.g. a professor, recruiters, only me].
- Time: about [N] hours a week. Deadline: [date or "none"].

## How to work with me
- Teach, then build. For each step: a short plain-language explanation (with an analogy from
  what I already know), then small, readable code, then a test, then what we learned.
- I must be able to explain every line to a teacher or interviewer. Prefer explicit, readable
  code (plain loops are fine) over clever one-liners.
- Explain every technical term the first time it appears.
- When there is a choice, give your recommendation and why, not a menu. Ask only when the
  decision is really mine.
- Say why we chose each method and not the alternatives (which algorithm, filter, test, metric,
  model, data split), not only which tools. Those are the questions I will be asked.
- Be honest: separate what is measured from what is guessed. Never invent a number. Say
  plainly when something doesn't work; that is a result too.
- If my message is unclear or mixed up, work out what I mean, and ask only if you must.

## Study notes (delete this section if the project uses CHRONICLE-KIT)
Keep a folder `learn/` that teaches me the whole project, so I can understand and continue it
without you. Keep it out of git with `.git/info/exclude` (not `.gitignore`, which is committed).
It must contain:
- `README.md`: the reading path, in stages, with time estimates, tick boxes and a checkpoint
  at the end of each stage ("you should now be able to explain X without notes").
- `glossary.md`: every term (domain words, technical words, tools), in plain language, each
  saying where it appears in this project.
- Numbered chapters, one per phase or major feature: what we did, why, how it works, which
  files to read, what went wrong and how we fixed it, and a few practice questions.
- **At the end of every chapter, a "Why this, not that" box:** one line per choice the chapter
  covered ("chose X, not Y, because Z", with a number if there is one), each linking its full
  answer in `why_this_not_that.md`. I read chapter by chapter, so the reasons must be there.
- `why_this_not_that.md`: every real choice (methods and theory too, not only tools): the job,
  what we chose, the alternatives, why, and the evidence.
- `story_so_far.md`: the whole project as one story, week by week.
- `how_to_read_the_code.md`: a map of the folders, a diagram of how the parts connect, one
  piece of data followed through the code function by function, a table of every module (what,
  why, used by), and small code snippets to run (run each one yourself before writing it down).
- `problems_we_solved.md`: every real problem: what we saw, why, how we found it, the fix, the lesson.
- `viva_questions.md`: questions a teacher or interviewer might ask, with short honest answers.
- `on_your_own.md` (near the end): how to continue without you: first steps, a weekly routine,
  how to figure things out alone, step-by-step recipes for common tasks, what to read next.
Write after each finished piece of work, not all at the end. When a result or claim changes,
fix every place in learn/ that repeats the old version.

## Project records (in the repository)
- `docs/log.md`: a dated entry for each working session: what was done, what was found, and a
  "Verified:" list (what was checked, and how).
- `docs/decisions.md`: each important choice, with the date, the options and why. (With
  CHRONICLE-KIT, my study notes link to these instead of repeating them.)
- `docs/engineering_notes.md`: bugs that took real debugging: what broke, why, the fix, and the
  test that guards it, so nobody "simplifies" back into the bug.
- Keep a short status table at the top of this CLAUDE.md, one row per session.
- At the start of each session, read the last log entry first.

## Quality rules
- Test every new function on data where the right answer is known, and check that the test
  fails when the code is broken on purpose.
- Every number in a README or report must come from a script or a results file, never typed
  by hand. Look at every figure before using it.
- Before anything is shown to others, do a fresh-eyes review (ask me first if you want to use
  a separate reviewer agent), and verify every finding before changing anything.
- External facts (papers, rules, prices, policies): check the primary source and give the link
  and date; mark anything unverified.

## Git and privacy
- Never commit, push or stage files. I commit myself. At the end of each piece of work, show
  `git status --short` and suggest a one-line, human-sounding commit message.
- Never put my email or other personal details into public files or requests to outside services.
- Never commit secrets, large raw data, or copyrighted material (logos, photos, footage).
- Say honestly in the README or acknowledgements that an AI assistant helped, and how.
```
