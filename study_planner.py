#!/usr/bin/env python3
"""
study_planner.py — turn an exam date + a list of topics into a day-by-day
study plan with spaced review built in. Zero dependencies (Python 3.8+ stdlib).

Usage:
    # interactive
    python3 study_planner.py

    # one-liner
    python3 study_planner.py --exam 2026-06-20 --topics "Calculus,Linear Algebra,Probability" --days-per-week 6

    # from a file (one topic per line)
    python3 study_planner.py --exam 2026-06-20 --topics-file topics.txt

The plan:
  * spreads first-pass study of each topic across the early/middle of your window
  * adds spaced reviews (+1, +3, +7 days) so you actually remember it
  * reserves the final 1-2 days for a full review before the exam
"""
import argparse
import datetime as dt
import sys


def parse_args():
    p = argparse.ArgumentParser(description="Generate a spaced-repetition study plan.")
    p.add_argument("--exam", help="Exam date, YYYY-MM-DD")
    p.add_argument("--topics", help="Comma-separated list of topics")
    p.add_argument("--topics-file", help="Path to a file with one topic per line")
    p.add_argument("--days-per-week", type=int, default=6,
                   help="How many days/week you'll study (1-7, default 6)")
    p.add_argument("--start", help="Start date YYYY-MM-DD (default: today)")
    return p.parse_args()


def prompt(msg):
    try:
        return input(msg).strip()
    except (EOFError, KeyboardInterrupt):
        print()
        sys.exit(0)


def get_date(s, label):
    try:
        return dt.date.fromisoformat(s)
    except (ValueError, TypeError):
        sys.exit(f"❌ '{s}' isn't a valid {label} (use YYYY-MM-DD).")


def load_topics(args):
    if args.topics_file:
        with open(args.topics_file, encoding="utf-8") as f:
            topics = [ln.strip() for ln in f if ln.strip()]
    elif args.topics:
        topics = [t.strip() for t in args.topics.split(",") if t.strip()]
    else:
        raw = prompt("Topics (comma-separated): ")
        topics = [t.strip() for t in raw.split(",") if t.strip()]
    if not topics:
        sys.exit("❌ No topics given.")
    return topics


def build_plan(start, exam, topics, days_per_week):
    total_days = (exam - start).days
    if total_days < 1:
        sys.exit("❌ Your exam date must be at least 1 day after the start date.")

    # which weekdays are "study days" — simple: study the first N days of each week
    def is_study_day(d):
        if days_per_week >= 7:
            return True
        # Monday=0 ... Sunday=6 ; study Mon..(Mon+days_per_week-1)
        return d.weekday() < days_per_week

    plan = {}  # date -> list of strings

    def add(day, text):
        if start <= day < exam:
            plan.setdefault(day, []).append(text)

    # spread first-pass study across the first ~65% of the window, study-days only
    study_days = [start + dt.timedelta(days=i) for i in range(total_days)
                  if is_study_day(start + dt.timedelta(days=i))]
    if not study_days:
        sys.exit("❌ No study days available — increase --days-per-week.")

    learn_window = study_days[: max(1, int(len(study_days) * 0.65))]
    for idx, topic in enumerate(topics):
        first_day = learn_window[idx % len(learn_window)]
        add(first_day, f"📘 Learn: {topic}")
        for gap in (1, 3, 7):  # spaced reviews
            add(first_day + dt.timedelta(days=gap), f"🔁 Review: {topic}")

    # final review days (last 2 days before exam)
    for d in (exam - dt.timedelta(days=2), exam - dt.timedelta(days=1)):
        add(d, "✅ Full review + practice questions")

    return plan, total_days


def render(plan, start, exam, topics, days_per_week):
    bar = "═" * 56
    print(f"\n{bar}")
    print(f"  STUDY PLAN  ·  exam {exam.isoformat()} ({(exam-start).days} days away)")
    print(f"  {len(topics)} topics · {days_per_week} study days/week")
    print(bar)
    if not plan:
        print("  (No activities scheduled — check your inputs.)")
        return
    for day in sorted(plan):
        label = day.strftime("%a %b %d")
        items = plan[day]
        print(f"\n  {label}")
        for it in items:
            print(f"     • {it}")
    print(f"\n{bar}")
    print("  Tip: 25-min focused blocks. Quiz yourself instead of re-reading.")
    print("  Verify any AI-generated facts before you trust them.")
    print(f"{bar}\n")


def main():
    args = parse_args()
    start = get_date(args.start, "start date") if args.start else dt.date.today()
    exam = get_date(args.exam, "exam date") if args.exam else get_date(
        prompt("Exam date (YYYY-MM-DD): "), "exam date")
    topics = load_topics(args)
    dpw = max(1, min(7, args.days_per_week))
    plan, _ = build_plan(start, exam, topics, dpw)
    render(plan, start, exam, topics, dpw)


if __name__ == "__main__":
    main()
