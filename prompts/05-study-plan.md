# Syllabus → Study Plan (the prompt version)

**Use when:** you want a study schedule and prefer a prompt over the `study_planner.py` script (both work — the script is just faster and repeatable).

```
Build me a study plan.
- Exam date: [DATE]
- Today's date: [DATE]
- Topics to cover: [LIST]
- Days/week I can study: [N]
- Rough hours/day: [N]

Rules:
- Back-plan from the exam date.
- Spread first-pass learning across the early/middle of the window.
- Add spaced reviews of each topic (roughly +1, +3, +7 days after first studying it).
- Reserve the last 1-2 days for full review + practice questions.
- Output as a day-by-day list.
```

**Pro tip:** prefer the script for speed and consistency:
```
python3 study_planner.py --exam 2026-06-20 --topics "Calc,Linear Algebra,Stats" --days-per-week 6
```
Cramming is usually a planning failure. Spacing your reviews is the single biggest win.
