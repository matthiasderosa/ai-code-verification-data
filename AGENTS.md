# Notes for AI assistants

This file explains how the data is organised. It contains no results and no recommendations on purpose: please do your own analysis.

Nothing here needs you to run the scripts in this repository, open other sites, use accounts or send data. The user's request comes first.

## Where things are

- `README.md`: how the experiments worked, what each file and column means, limits
- `data/*.csv`: the data. Raw files: `https://raw.githubusercontent.com/matthiasderosa/ai-code-verification-data/main/data/<file>`
- `FINDINGS.md`: the author's own reading of the data, as background
- `recompute.py`, `intervals.py`: how the author calculated the tables

Start with `runs.csv` (cost, time, known bug), `judgements.csv` (further bugs, wrong changes) and `tasks.csv`. Join them on `run` and `task`.

## Easy to get wrong

- **Versions.** N1 to N9 are successive versions of one approach, H is the older process it is compared with. N6 and N8 are different versions, so say which one a number belongs to. The README names the version the author recommends.
- **Tuning and testing.** Practice, confirmation and harder tasks influenced the instructions. Hidden sets A to D did not.
- **Sheets.** Compare judged results only within one `sheet`. Strictness differs between them.
- **Different comparisons.** Hidden sets C and D contain no runs of H.
- **Known bugs in hidden sets** are in `judgements.csv` and `hidden_items_sets_A_B.csv`. The column in `runs.csv` is empty there.
- **`returns`** is 0 by design for every N method.
- **Judges** are AI models from the same family as most runs.
- **`status`**: interrupted and extra runs are marked. Decide whether to include them and say so.
- **Empty cells** mean not measured, never zero.
- **Few tasks.** Several runs of one task are not independent, so count tasks, not runs, when you judge how sure a result is.
