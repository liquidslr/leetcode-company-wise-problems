# NVIDIA Solutions

This folder contains worked solutions for **NVIDIA** LeetCode problems, organized by the same time windows as the CSV lists.

## Structure

```text
NVIDIA/
  1. Thirty Days.csv
  2. Three Months.csv
  3. Six Months.csv
  4. More Than Six Months.csv
  5. All.csv
  solutions/
    All/
      <problem-slug>/
        README.md          # problem definition, examples, constraints, notes
        solution.py        # solution shells (Attempt A = me, Attempt B = colleague)
        test_solution.py   # runnable tests (also pytest-compatible)
```

- `solutions/All/` maps to `5. All.csv` (current focus).
- Add `solutions/30-days/`, `solutions/3-months/`, etc. later if you want to work by other windows.

## CSV status column

Each NVIDIA CSV now includes a `Status` column:

- `Unsolved` — not solved yet
- `Solved` — solved and verified (optionally add a note/path, e.g. `Solved (solutions/All/two-sum)`)

When a problem is solved here, mark it `Solved` in the relevant NVIDIA CSV(s). If the same problem appears in another company's CSV later, mark that CSV as solved and point to the existing solution path (do not duplicate the solution).

## Workflow

1. Pick the next problem from `../../TRACKER.md` (or from `../5. All.csv`).
2. Open `solutions/All/<slug>/README.md`.
3. Implement in `solution.py`:
   - `*_attempt_a` = me
   - `*_attempt_b` = colleague
4. Set the default export (`solve = ...` or class alias) to the attempt you want to test.
5. Run tests from inside the problem folder:
   - `python test_solution.py`
6. When verified:
   - update `Status` in `../5. All.csv` (and any other NVIDIA CSV containing the problem)
   - update `../../TRACKER.md`
   - add a row to `../../PROGRESS_LOG.md`

## Language

- Default: **Python** (favored).
- If a problem is better suited to another language, note it in the tracker/CSV and add the appropriate files in the same folder.

## Large solutions

If an approach grows large, split into a module but keep `solution.py` as the stable entry point:

```text
solutions/All/<slug>/
  README.md
  solution.py          # entry point / exports
  approach_a/
    __init__.py
    ...
  test_solution.py
```
