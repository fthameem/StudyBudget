# StudyBudget
A reproducible mathematical optimization project for the Global Mathematical Modeling & Innovation Challenge.

## Run
Open index.html in a browser for the interactive model. No installation or internet is required.

For the independent Python implementation, use Python 3.10 or later with no external dependencies. From this folder run

    python3 model.py
    python3 -m unittest -v

The first command regenerates results.json. The second runs five tests. To reproduce the main result, inspect the first record in results.json. Topic order is calculus, chemistry, programming, linear algebra.

## Research question
How should a student allocate six hours of study among four courses when each extra block has diminishing value?

## Method
Let x_i be integer 30-minute blocks for subject i, w_i the assumed urgency weight, and B the block budget. Maximize

    U(x) = sum_i w_i * sum_{k=1}^{x_i} 1/k

subject to sum_i x_i = B and 1 <= x_i <= 6. Base weights are (5,4,3,2), and B=12. The utility is an illustrative score, not a measured grade gain. The model assumes independent courses, identical block length and decreasing marginal benefit. All inputs are synthetic.

The Python solver enumerates all feasible integer tuples using exact rational arithmetic. Ties use lexicographically largest allocation. The comparison baseline divides the budget as evenly as possible, giving any remainder to subjects in listed order. The HTML implementation uses floating point arithmetic with a tolerance for ties.

## Validation
At B=5, starting from one block per subject, the next marginal values are 2.5, 2, 1.5 and 1, so the fifth block goes to calculus. The automated tests check this known case, equal weights, feasibility and baseline dominance for every budget, invalid inputs, and agreement in utility with a separately implemented greedy algorithm. For decreasing marginal gains, the greedy algorithm selects the highest available next marginal gain, providing an independent check.

## Base result
At B=12 the solver recommends (5,4,2,1), or (150,120,60,30) minutes. Utility is 26.25 compared with 25.6667 for the equal allocation (3,3,3,3), an improvement of about 2.27% in modeled utility. This small improvement may not justify the extra complexity if weights are uncertain.

## Sensitivity
At B=8 and the original weights, the allocation is (3,2,2,1), utility 21.6667 versus 21. At B=16 it is (6,5,3,2), utility 29.8833 versus 29.1667. With B=12 and weights (2,4,3,5), the allocation changes to (2,4,2,4), utility 26.25 versus 25.6667. The priority ordering changes with the assumed needs. Test other settings in index.html.

## Limitations
Weights and the harmonic return curve are assumptions. The model could mislead when subjects require prerequisite work, deadlines differ sharply, or a student needs uninterrupted long sessions. Collect practice-test results and time logs before using the score for consequential decisions.

## Sources and AI disclosure
Inputs are synthetic and the equations are defined above. OpenAI ChatGPT assisted in drafting the model, code, tests and documentation. Automated tests and an independent greedy calculation checked numerical outputs. The participant should personally rerun the model, review the assumptions and update the disclosure to reflect their own contributions before submitting.
