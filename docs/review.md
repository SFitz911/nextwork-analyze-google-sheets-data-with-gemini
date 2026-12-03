# Review

**What I tested:** whether the model's numbers survive a check formula.

**What the check found (docs/sheet-tools/checks.txt)**
- Best month and region: the model said May North, 1,620. Correct.
- May total: the model said 2,010. Correct is 1,620 + 1,390 = 3,010.
- Growth March to May: the model said -9.48% ("a slight decrease"). Correct is +35.6%.

**Problems with its formulas**
- They use `"March"`, `"April"` and `"May"` while the data says Mar/Apr/May, so the SUMIFs would return 0 for March and April.
- They use the range A2:A5 for six rows of data, so the last two rows are missed.
- The running-log formulas filter a whole year (2023) while claiming "this month", and the pace formula divides by a sum of dates.

**What was fine:** the pivot-table chart steps.

**Verdict:** partial. This run is the best argument for the check-first workflow: one wrong addition flipped growth into a decline.
