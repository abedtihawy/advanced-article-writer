# Evaluation results

**Date:** 2026-12-05 · **Scenarios:** 9 · **Runs:** 1 per scenario per configuration

Each scenario was run twice on the same model: once with the skill installed and once without it. A grader checked each answer against 3 to 5 written expectations (see `plugins/advanced-article-writer/evals/`).

| | With skill | Without skill |
|---|---|---|
| Checks passed | **32 / 32** | 26 / 32 |
| Average pass rate per scenario | **100%** | 82% |
| Average time | 78 s | 53 s |
| Average tokens | ~66k | ~51k |

## Per scenario

| Scenario | With skill | Without skill |
|---|---|---|
| Arabic RTL article | 3/3 | 3/3 |
| "Choose for me" defaults | 4/4 | 3/4 (cited studies with no source links) |
| Conflicting requirements | 3/3 | 2/3 (ran past the one-page limit) |
| Direct mode, full brief | 5/5 | 5/5 |
| Follow-up article | 4/4 | 4/4 |
| Guided mode, thin request | 3/3 | 0/3 (wrote a full article without asking anything) |
| Research and citation integrity | 3/3 | 3/3 |
| Revision preserves content | 3/3 | 3/3 |
| Translation keeps original | 3/3 | 3/3 |

## What this does and doesn't show

- The skill's clearest gains are **asking the right questions before writing**, **linking every figure to a real source**, and **respecting length limits**.
- In 6 of 9 scenarios a strong model without the skill also passed. The skill costs about 25 seconds and ~15k tokens more per answer.
- This is a **single run per scenario**, so the numbers show direction, not statistical certainty. A tenth scenario (`delivery-formats-and-evidence`) was added after this run and has not been scored yet.

The scenarios live in `plugins/advanced-article-writer/evals/` (one `prompt.md` and a `graders/` folder each), so you can rerun them or add your own.
