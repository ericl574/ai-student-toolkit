<div align="center">

# 🎓 AI Student Toolkit

**Use AI to save ~10 hours a week as a student — to learn faster, not to cheat.**

A free, open-source kit of battle-tested prompts + a zero-dependency study planner.
No account. No API key. Works with ChatGPT, Claude, Gemini — any AI.

</div>

---

## What's inside

| Part | What it does |
|---|---|
| 🗓️ **`study_planner.py`** | Turn an exam date + your topics into a day-by-day plan with **spaced review** built in. Pure Python, no dependencies. |
| 📝 **`prompts/`** | A categorized prompt library: lecture→notes, readings→summary, notes→flashcards, ethical essay research, study planning. |
| ⚖️ **`ETHICAL_USE.md`** | A clear, honest line between *using* AI and *cheating*. Read it. |
| 📂 **`examples/`** | Real example output so you know what to expect. |
| 📘 **`free-guide/`** | A free PDF guide — **"Save 10 Hours/Week"**: 10 workflows, 20 prompts, a 7-day plan. [Download it.](free-guide/AI-Student-Toolkit-Save-10-Hours.pdf) |

## Quick start

**Use the prompts** — open anything in [`prompts/`](prompts/), copy it into your AI, fill in the `[BRACKETS]`. That's it.

**Run the study planner** (Python 3.8+, nothing to install):
```bash
python3 study_planner.py --exam 2026-06-20 --topics "Calculus,Linear Algebra,Probability" --days-per-week 6
```
or just run `python3 study_planner.py` and answer the prompts.

<details>
<summary>Example output</summary>

```
══════════════════════════════════════════════════════
  STUDY PLAN  ·  exam 2026-06-20 (19 days away)
  4 topics · 6 study days/week
══════════════════════════════════════════════════════

  Mon Jun 01
     • 📘 Learn: Calculus
  Tue Jun 02
     • 🔁 Review: Calculus
     • 📘 Learn: Linear Algebra
  ...
```
Full example in [`examples/example-study-plan.md`](examples/example-study-plan.md).
</details>

## Why this exists

Most of a student's week goes to *busywork* — reformatting notes, re-summarizing readings, making flashcards, planning. AI handles the busywork in seconds so you can spend your time on the part that actually counts: **thinking and remembering.**

This isn't a cheating tool. Every prompt is designed to help you *learn faster*, and there's an honest [ethical-use guide](ETHICAL_USE.md) baked in.

## The 6 core workflows
1. **Lecture → structured notes** (with a built-in self-quiz)
2. **Readings → summary** (without losing the argument — and a spot-check list)
3. **Notes → flashcards** (Anki-ready, active recall)
4. **Essay research & planning** (you still write it)
5. **Syllabus → study plan** (the planner above, or a prompt version)
6. **Verify before you trust** — AI hallucinates; the toolkit reminds you to check

## Contributing
PRs welcome — add a prompt that's genuinely saved you time, or improve the planner. Keep it useful, honest, and beginner-friendly.

## License
[MIT](LICENSE) © 2026 Eric Liu. Free to use, share, and build on.

---

<div align="center">
<sub>If this saved you time, a ⭐ helps other students find it.</sub>
</div>
