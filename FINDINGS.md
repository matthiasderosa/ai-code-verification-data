# Findings

Research came in at three points. Before the first run on 24 December we read about 50 sources, among them [Luyten et al.](https://arxiv.org/abs/2612.28759), published a week earlier. On 25 December we read reports about AI software factories; some of their ideas went into N9, which did not help. Four literature searches on 27 December, after the experiments, tried to refute the novelty of each result. Most did not survive as new and are listed as confirmations. What remains is one comparison we found no direct precedent for, two small case observations, and the data. The sections on escaped bugs, everyday cost and merge checks were added later the same day and describe this one project; their novelty was not checked.

One project, AI judges, mostly verification rather than building. Read the [limits](README.md#limits-please-keep-them-in-any-report) before quoting. Square brackets are 95 % intervals over tasks, computed by `intervals.py`. Prices are API list prices.

## Key finding: two complete processes on the same tasks

One process has five roles that hand work back and forth: blind test author, test review, rework, review, fault injection. The other has two independent runs that verify and repair by themselves. An early version (N6 in the data) or the final one (N8) of the second ran against the first on four task sets:

| Task set | API cost per task | Minutes per task | Known bugs fixed |
|---|---|---|---|
| Hidden set B, 13 tasks (final version) | $10.16 → $6.41, −37 % [−47, −23] | −38 % | 4 → 5 of 5 |
| Harder tasks, 8 × 2 (final version) | $10.24 → $6.06, −41 % [−47, −34] | −45 % | 15 → 16 of 16 |
| Hidden set A, 13 tasks (early version) | $7.73 → $4.99, −36 % [−44, −24] | −45 % | 4 → 4 of 7 |
| Confirmation, 13 tasks × 4 (early version) | $10.43 → $6.02, −42 % [−49, −33] | −45 % | 31 → 33 of 40 |

- **Solid:** cheaper and faster on all four sets.
- **Not solid:** "just as good". The new process never fixed fewer known bugs, but the two hidden sets contain only 12 of them. The other two sets repeat tasks that influenced the prompts.
- **Less solid:** AI judges counted 1.5 to 2.4 times as many real bugs fixed. They could often tell the two processes apart. Part of the lead is permission, not skill: the new process repairs what it notices, the five roles more often only report it. Counting bugs fixed **or** reported on the harder tasks, the lead shrinks from 2.4 to about 1.8 times.
- **It still misses a lot:** on hidden sets C and D, where the five roles did not run, the final version fixed the known bug in 9 of 24 and 6 of 24 runs. It fixed none of the bugs visible only in a browser (0 of 16 chances); these runs had no browser. With the browser add-on it was 6 of 16.
- **What the runs broke:** in the two final-version comparisons above, both processes made one wrong product change each in 29 runs. That is too few to call them equally safe: the true rate could be anywhere from near zero to about 18 %. In the tests against its own variants, the final version made one in 24 runs, twice. One of these two was **severe**. While we were still tuning, it was less even: 3 in 26 runs against none in 13. Over all judging sessions, the final version made 6 in 103 runs. The early version was clearly worse than the five roles in the confirmation (9 against 3, 52 runs each) and equal on set A (none).
- **False alarms:** one wrong finding each on set B (final version). On set A the early version had 7, the five roles 4, which missed our rule.
- **Not separated:** roles, blind tests, hand-backs and repair rights all changed together. We cannot say which one mattered.

**One run may go a long way.** On the eight harder tasks we also judged the state after the first of the two runs:

| Per task, 8 tasks | Five roles | One run | Two runs |
|---|---|---|---|
| Bugs fixed (one judging session, J13) | 2.6 | 4.6 | 5.7 |
| API cost | $10.27 | $3.50 | $6.06 |
| Minutes | 30 | 9 | 15 |

One run fixed 1.8 times as many bugs as five roles [1.2, 2.4] at a third of the cost. It missed one of 16 known bugs, the five roles none of 8. We still keep the second run: without it, 19 % of the fixed bugs are lost, and our limit was 15 %. This is a hint, not proof: eight tasks, AI judges, tasks that influenced the prompt, and one pass of the five roles against two.

**Closest earlier work:**
- [CRBugBench](https://arxiv.org/abs/2610.13668) tests review agents on 1,000 real bugs from 98 public repositories. Multi-agent set-ups found 2.8 points more on average at 3.68 times the cost. It measures finding bugs, not repairing them.
- [Rajan](https://arxiv.org/abs/2511.16708v4) splits one AI judge into four specialist roles and finds no measurable gain. Cite version 4: versions 1 to 3 claimed the opposite.

We found no work that compares a multi-role process with runs that verify **and repair** on the same real bugs. Our first searches missed both papers, so there may be more.

**What it means for you:** each role has to earn its cost on your own past bugs. If reviewers may repair, count what they break.

## Case observations

**Self-planted bugs pointed to the wrong test suite.** An AI-written suite looked better than the existing tests on bugs planted by its own author, and worse on bugs an independent reviewer had fixed in writing before reading the suite.

| Bugs planted by | New suite | Existing tests |
|---|---|---|
| Author of the new suite, first attempt | 35 of 40 | 32 of 40 |
| Independent reviewer | 6 of 20 | 10 of 20 |

After rework, the suite reached 39 of 40 on the author's bugs. Corrections that came out of the review raised the other score to 13 of 20. They were made knowing the review, so only the first scores are a fair comparison. Other suites in `new_test_suites_reviewed.csv` do not all show this pattern. It is one suite, and the difference is within chance. That the source of planted bugs changes the score is [known since 2005](https://bowringj.people.charleston.edu/classes/csci%20362/docs/MutationTesting.pdf). *For you: let someone who has not seen the tests plant the bugs, and score the old tests too.*

**Fewer questions, same open points.** On hidden set B, the new process asked 83 % fewer raw questions (47 → 8). Distinct questions plus stated assumptions stayed at 28.5 each. Its instructions allow only two assumptions per run. The earlier version without that cap asked a third fewer questions on set A, but questions plus assumptions tripled (15.5 → 49.5). Other work shows that agents also [leave decisions out of their reports](https://arxiv.org/abs/2610.01769), so the true number may be higher. *For you: if you track autonomy by questions, count assumptions too.*

## What the old process let through

We searched all 28 product changes merged between 16 and 24 December 2026 for bugs again. A candidate counted only if an independent run reproduced it with its own test. The rules were fixed before the first search.

| | Changes with an escaped bug |
|---|---|
| All | 7 of 28, 25 % [13, 43] |
| Higher risk (core logic, database, server, solver) | 7 of 21 |
| Lower risk (interface, texts, settings) | 0 of 7 |

- **Nine confirmed bugs:** six medium, three minor, none severe. Four were new regressions, five were promises the change did not keep.
- **One reaches users of the app today.** The other eight sit in a component that is not switched on for them yet.
- **Several share a cause:** four of the nine appear when a time limit is reached or an answer does not arrive. In one case the test had stopped the clock exactly at the deadline and stayed green. With a running clock, nothing was saved.
- **It is a lower bound.** In five of the six largest changes, a second blind search found two of the first search's five candidates. It added one, which the spec openly allows; that one is not in the data table.

Do not compare this with revert rates: a revert is a bug someone noticed, this is what a search found. All 28 changes come from the old process, so the numbers say nothing about the new one.

*For you: search a sample of merged changes on purpose. Waiting for reopened tickets shows too little.*

## What it cost in everyday use

For 38 merged product changes from November 2026, the old process cost $26 per change (median, list prices, supervision not included). Without the first build it was $21, against $9 per task in the experiment (median of all 116 runs of the old process).

- **About half went into rework** (49 %, discarded attempts not counted), three quarters of that into tests and scenarios, not product code.
- **Changes were sent back four times** (median), against once in the experiment.
- The process was younger, the models older and the tasks different. The gap has no single cause.

*For you: do not budget from experiments. Measure cost per merged change.*

## What the merge checks caught

82 merged changes, 16 to 24 December. Red steps in all their check runs:

| Cause | Red steps |
|---|---|
| Flaky test or overload | 44 |
| Environment | 25 |
| Process rule, mostly checks started before approval | 24 |
| Unclear | 3 |
| **Real defect** | **4** |

These are only changes that were merged in the end. Attempts that were closed are not included.

## The data

653 runs with cost, time and outcome, rules written before the first run of each main comparison ([not verifiable from here](README.md#how-a-run-works)), hidden tests from later fixes, failed experiments included. Each ingredient exists elsewhere; we found no public set that combines them for complete verification processes on one agent-built application. We read 20 pages from 14 companies about their own software factories. Six companies give a quality number, mostly reverts, for example [Anthropic](https://claude.dev/blog/our-prs-doubled-every-45-days/) and [Microsoft](https://devblogs.microsoft.com/dotnet/ten-months-with-cca-in-dotnet-runtime/). None says how many bugs slip through, and none compares two processes on the same tasks with bugs as the outcome. This was a selection, not a census. [Socket](https://arxiv.org/html/2610.36254v1) does report that at least 5.6 % of issues marked as fixed were not.

The application itself is private. You can recompute our numbers, but not rerun the tasks.

## Confirmations

Known before, seen again here.

| Known | Here | Earlier work |
|---|---|---|
| More roles or agents cost more, often without better results | see key finding | [Luyten et al.](https://arxiv.org/abs/2612.28759): with the newest models, one optimised agent matched or beat every multi-agent system tested, usually at lower cost; [Finster](https://bryanfinster.substack.com/p/agentic-workflows-do-agents-work), [Prajapati, Mohite](https://arxiv.org/html/2607.26922), [Lyu et al.](https://arxiv.org/html/2611.33893); [CRBugBench](https://arxiv.org/abs/2610.13668), [Rajan v4](https://arxiv.org/abs/2511.16708v4); against it: [AgentCoder](https://arxiv.org/html/2312.13010) |
| Reviewers that rewrite code also damage correct code | early version: 9 vs 3 wrong changes in 52 runs each; final version: 1 vs 1 in 29 | [Wang-Lin et al.](https://arxiv.org/html/2609.10123), [Xiang et al.](https://arxiv.org/html/2607.21656) |
| Agents test better when they use the running UI | +38 % bugs fixed [15, 73] for +10 % cost, but it missed its own success rule | [TDDev](https://arxiv.org/html/2605.17242), [GUITAR-Bench](https://arxiv.org/html/2611.35635) |
| Model agreement does not prove a clear spec | in 4 of 9 known gaps, all three readers agreed on what was later decided differently | [Richter, Papadakis](https://arxiv.org/abs/2607.01953) |
| A second, fresh pass finds more | +23 % bugs fixed [4, 44] for +73 % cost | not searched |
| One run does not find everything | a second run on the same task: +28 % distinct bugs | not searched |

## What did not work

- **Longer instructions:** adding lessons learned gave +2 % bugs fixed [−13, +15].
- **One extra sentence against over-strict tests:** 104 → 45 cases looked like a success, but one task caused half of the 104. The interval runs from −98 to +271 %, so nothing is shown.
- **More tests:** 178 additional test cases raised the catch rate for seeded bugs only from 46 to 51 of 60.
- **Our own targets:** N8 used 67.8 % of the weighted tokens on hidden set B, the limit was 66.7 %. On set A, the early version missed two rules: tokens (68 %) and wrong findings (7 vs 4). `data/rules_fixed_in_advance.csv` lists the rules of all comparisons and final tests, `data/rules_tuning_studies.csv` those of the tuning studies, including where we did not follow them.
- **Models as judges of over-strict tests:** an Opus–GPT pair flagged 10 of 15 over-strict tests, but also 5.5 of 15 good ones, mostly UI tests. [Aggarwal and Hu](https://arxiv.org/html/2611.31839) did far better on public benchmarks: 89 % found, 4 % false flags, for the pair and for Claude alone (GPT alone: 18 %). So this is a limit of our set-up or our tests, not of models in general.
- **A foreign model as second reviewer, and two models reading the spec before the build:** neither reached the target set beforehand.
- **Not shown:** daily use of the new process, large features, bugs that surface months later.
