# Project title
StudyBudget — Allocate Study Time With Mathematical Optimization

## Track
Optimization & Decision Science

## Short description
An interactive study planner that allocates limited time across courses using diminishing returns, then tests how the recommendation changes with priorities and available time.

## Inspiration
When several exams are close together, dividing study time equally can overlook differences in urgency. We explored how a simple mathematical model could make the trade-off visible.

## What it does
StudyBudget compares a recommended allocation with an equal-time baseline. Reviewers can change the study budget and course priorities in the offline dashboard and immediately inspect the allocation and utility score.

## How we built it
The model uses integer 30-minute blocks and a harmonic utility function. A Python solver enumerates feasible allocations using exact fractions. An HTML and JavaScript dashboard implements the same decision rule for interactive exploration.

## Challenges and validation
We checked feasibility, baseline performance and a hand-calculated five-block case. Five automated tests also compare the exhaustive solver against a greedy method across budgets and multiple weight settings.

## Results and trade-offs
With 12 blocks and weights (5,4,3,2), the model allocates (5,4,2,1) and scores 26.25 versus 25.6667 for equal time. This is approximately 2.27% greater modeled utility. With weights (2,4,3,5), the recommendation becomes (2,4,2,4). The gain is modest, so a simple equal split may be preferable when urgency estimates are unreliable.

## What we learned
An optimum depends on the assumptions behind the objective. The score does not predict grades. A future study could estimate marginal gains from practice-test results and investigate dependencies between topics.

## Reproduce
Open index.html locally, or run python3 model.py in the project folder. The first results.json entry contains the base output. Run python3 -m unittest -v for validation. Provide a public, accessible copy of the project when submitting.

## AI assistance
OpenAI ChatGPT assisted with drafting code, mathematical framing, tests and documentation. Numerical outputs were checked using automated tests and an independent greedy implementation. Review and update this statement to describe your own verification and contributions before submission.
