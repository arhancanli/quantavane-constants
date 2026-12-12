# Named constants: best known bounds, who holds them, and checkers

A living table of named mathematical constants. For each bound it gives the best value we know of, who holds it and
where it is published, Quantavane's own certified bound where we have one, and a program that checks it.

## The files

`constants.csv`, one row per bound (a constant with a lower and an upper bound has two rows):

| column | meaning |
|---|---|
| `id` | `QV-...` for a bound of Quantavane's own (`quantavane_best` says whether it is still the best we know); `T-<n>-l` / `T-<n>-u` for the lower / upper bound of constant `<n>` in Terence Tao's table of optimization constants |
| `constant` | its name |
| `field` | the area of mathematics (for `T-` rows, see the constant's page) |
| `bound` | `lower` or `upper` |
| `best_known` | the best bound, as the source prints it (a value in parentheses with `*` is a bound that table marks with its asterisk) |
| `holder` | who holds that bound: the reference printed next to it, with the citation from the same page |
| `holder_source` | where it is published |
| `quantavane_bound` | our own certified bound, if any |
| `quantavane_best` | `yes` when our bound is the best we know of |
| `checker` | a program that checks the bound or rows posted for the constant |
| `status` | how the row is established |
| `notes` | the previous best, the holder of a starred value, and anything a reader should know |
| `holder_check` | how the holder was read, and against which file |

`replays.csv` lists the 121 replay folders of github.com/arhancanli/quantavane-replays used in the `checker` column,
the constant each one replays, and how that was established (the folder's own heading, the replay repository's
README, or the folder name).

## What is in it

- **6 `QV-` rows; our certified bound is the best we know of on 4 of them** (refreshed 12 December 2026):
  - the union-closed sets constant, c_UC >= c* + 3.69e-4 = 0.38325425996679779 (github.com/arhancanli/quantavane-union-closed;
    two programs; in Lean so far only the scalar layer, the box layer is being built);
  - the off-diagonal Ramsey exponents on l/k in [0.201, 0.2725] (Theorem O, github.com/arhancanli/quantavane-diagonal-ramsey;
    compared with Chen, Fan and Wang at the grid points j/4800). On (0.2725, 1] Chen, Fan and Wang (arXiv:2612.04894) are lower;
  - the smallest rank at which the van Emde Boas-Kruyswijk conjecture fails for C_6^r: D(C_6^13) >= 67, so
    D(C_6^r) > 5r + 1 from r = 13, where Gao, Geroldinger, Wang and Zeng (arXiv:2611.24775) showed it from r = 23
    (github.com/arhancanli/quantavane-davenport-c6);
  - the Euclidean TSP (Beardwood-Halton-Hammersley) constant, beta >= 0.64309: Dong and Cao's lower-bound formula
    (arXiv:2610.02809, Theorem 3.11) with their certified C_5 and our sharper certified C_3 >= 0.0114906 and
    C_4 >= 0.0055846 (theirs 0.0111353, 0.0050406), above their 0.6421913
    (github.com/arhancanli/quantavane-replays, improvements/c12_bhh_lower).

  Each has two separately written checkers and a referee inside Quantavane. None is peer reviewed yet.
- **Superseded, kept as history:**
  - the diagonal Ramsey growth base: our R(k,k) <= (3.4827 + o(1))^k is beaten by Chen, Fan and Wang's 3.4451
    (arXiv:2612.04894). Our 3.44345, built on their method, has its certificate checked by two programs; its full Lean
    build is in progress and it is not published yet, so it is not claimed here;
  - the signed third autocorrelation constant (1d): our C_1d <= 1.4513061918499 ([Can2026b] on the constant's page) is
    beaten by later rows (best on the page 1.451299672123143*, [VH2026d]) and by open pull request #694 (1.4512995671374815),
    whose witness we re-checked exactly with two programs.
- **139 constants of Terence Tao's table** (github.com/teorth/optimizationproblems), 278 bounds, as listed on its main
  branch at commit b722cb9 (12 December 2026, 09:17 UTC). Imported first at 87b4ebb (28 October 2026: 120 constants, 240
  bounds); on 12 December 2026 the 19 constants added since then were imported (38 rows) and every one of the 240 rows was
  re-read at b722cb9: 128 changed value. A changed row's `notes` gives the previous value and the date of the
  upstream 'Recent progress' entry for the new bound.
  - Holders are read against the constant's own page at b722cb9: the last row of the page's bound table that carries the
    listed value; 13 rows were read by hand (the page writes the value in another form). `holder_check` says which.
  - Two separately written programs check the import (both re-runnable from the upstream text alone): every listed value
    equals the upstream summary table, every holder key occurs in the page's bound table for that side; a planted wrong
    value is refused.
  - Some replays in github.com/arhancanli/quantavane-replays check rows that are no longer the best; the replay folder
    names the rows it checks.
- **Notes kept from the 87b4ebb import (superseded where the table above is newer):**
  - The minimum overlap constant (1b): on 12 December 2026 its page lists 0.38063623 ([Sam2026i], 7 December 2026,
    Lean-formalized) as the best lower bound and 0.380854896856520233* ([Qua2026], 9 December 2026) as the best upper bound.
  - Constants 1a and 1d: open pull requests #692 (C_1a <= 1.5026646133344291) and #694 (C_1d <= 1.4512995671374815); we
    re-checked both witnesses exactly with two programs (confirmations, not our bounds).
  - Several rows have open pull requests in Tao's repository.

  Rows are refreshed from each source.

## Submitting a bound

Open an issue with the "Submit a bound" form, or a pull request adding one CSV file under `submissions/`
(same header as `constants.csv`). Every row must pass `python3 scripts/check_submission.py submissions/<file>.csv`
(header, required fields, bound direction, no ties); the bound itself is then checked by running the checker command
you give or by reading the cited theorem, and the row is merged with its source credited. The red control
`python3 scripts/check_submission.py scripts/red_example.csv` must print FAIL.

## Counting rule

A row says `quantavane_best = yes` only when our bound is certified by two separately written programs, has passed a
fresh referee, and beats every bound we found at the source on the same day. A tie is not a record. Rows that restate
another table credit it and its sources; we add checkers, never a claim.

## Licences and credit

The data of this repository is CC BY 4.0 (`LICENSE`). The `T-` rows restate bounds and references from Terence Tao's
table, which is under the Apache License 2.0 (a copy is in `LICENSE-teorth-optimizationproblems`); please cite that
table and the papers it cites.

## How to cite

```bibtex
@misc{quantavane-constants,
  author       = {Canli, Arhan},
  title        = {Named constants: best known bounds, who holds them, and checkers},
  year         = {2026},
  howpublished = {\url{https://github.com/arhancanli/quantavane-constants}},
  note         = {Quantavane; data CC BY 4.0}
}
```

Known uses of this work are listed in [USED_BY.md](USED_BY.md). If you use it, please open an issue or a pull request
with a link so that yours can be added.

## Authorship and the role of AI

Author and maintainer: Arhan Canli (Quantavane), who takes responsibility for this table.

The searches, checks, programs and text here were produced by AI agents (Claude, by Anthropic) working for Quantavane
under Arhan Canli's direction. Bounds marked as ours are verified by two independent programs and an internal referee;
they are not yet peer reviewed. The holder column restates what the cited pages print; it is not an independent
check of priority.
