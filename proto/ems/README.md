# Does Energy Minimization Search fit anything here?

[EMS](https://github.com/energy-based-model/ems) ([arXiv:2612.07853](https://arxiv.org/abs/2612.07853), code read at
`7fc2dc1`) learns one energy whose low points are valid answers, adds it up over the pieces of a larger problem, and
solves by descending from many random starts. Checked on 2026-12-10 and 11 for
[this task](../../.tasks/task-ems-fit.md).

**Answer: not enough to adopt it now.** It works as published. In the one place here with its shape, it did about as
well as a control that needs no model.

| Where | Finding | Basis |
|---|---|---|
| M05 α-centre search | No demonstrated difference from screening ordinary seeds; a hint in its favour at 9 α | [tested](../../nuclear/anytime/emsseed.md) |
| Rules we can state exactly (register allocation, scheduling, small SAT) | Use an ordinary solver | 8-Queens control below; the rest is reasoning |
| Nuclear masses and other single numbers | Unlikely to beat the current baselines. The ideal EMS field is a conditional average, which plain regression gives directly. Its strengths are several distinct answers, or many coupled ones | reasoning, not tested |
| dllm | Would mean training a new language model | reasoning, not tested |
| An EMS package in ILK | Feasible (396,417 parameters for 8-Queens; the new column would be an energy's gradient), but nothing here needs it | reasoning, not tested |

## 8-Queens: is the learned energy needed?

128 candidates and 20 steps, 100 trials, except the last row.

| Energy | Solved, lowest-energy board | Solved, any of the 128 boards |
|---|---:|---:|
| The authors' code, unmodified, trained here (seed 0) | **100** | not measured |
| `ideal`: exact minimiser of the paper's matching loss, no network | 33 | 64 |
| `sums`: rows and columns sum to 1, diagonals hold at most one | 8 | 8 |
| `nearest`: distance to the nearest valid line | 0 | 0 |
| min-conflicts, an ordinary local search | 100 | – |

- **The published result reproduces**: 100/100 with 128 and with 256 candidates, 5/100 with one.
- **For this kind of search the network matters.** That was not what we expected. An energy that states the rules is
  not enough; the landscape also has to be easy to descend. `ideal` lacks the paper's ranking loss, without which the
  paper reports 77 (at λ = 16; we used the released 12). Its boards are ranked by `nearest`, because it has no
  closed-form energy.
- **For the problem itself it does not.** Min-conflicts solves every board in tens of milliseconds of plain Python.
- **When answers can be checked exactly, check every candidate** instead of trusting the lowest energy: 33 became 64
  at no extra descent.

Run [`queens_control.py`](queens_control.py) (NumPy; about 20 minutes, so use tosh). Output:
[controls](results/queens-8.txt) and [the authors' code](results/upstream-8-queens.txt). Two things
differ from their setup: the training file is one valid board written by hand in their generator's format, and data
loading ran in the main process.
