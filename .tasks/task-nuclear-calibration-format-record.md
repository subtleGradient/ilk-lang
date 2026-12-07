---
id: task-nuclear-calibration-format-record
level: low
status: done
blocked_by: []
---

# Record what the two pilots changed about the solution format

The calibration component requires this before scaling up. The lessons are scattered:

- The atomic pilot showed that zero-tick timing of tiny kernels needs frozen batch timing
  ([C receipt](../nuclear/cases/H-A6-replay-v1/receipts/C-v1a.md)), and that a reference taken from a CODATA
  adjustment cannot validate prediction.
- The nuclear pilot showed the need for fitted-bank pinning, grid and channel regulation, lowest-eigenvalue
  certification and a separate assembly bound (`task-nuclear-pilot-nucleus` Evidence). It also showed that gas
  totals need primitive counts.
- Partial gas went unreported against the schedule.

The [v1 template](../nuclear/solutions/v1/template.md) has not changed since `972f312`.

Done when a short dated changelog section in `nuclear/solutions/v1/` (or a v1.1 template) lists each
pilot-driven change or open question, with a link to its source receipt. It must also say which changes are
adopted and which are only proposed. Pending a ratified standard, label it UNRATIFIED.

## Evidence (2026-12-07)

[Pilot changes](../nuclear/solutions/v1/pilot-changes.md) sits next to the template. It is a dated section,
labelled UNRATIFIED, with 11 lessons. Each lesson gives its source receipt and is marked adopted, covered or
proposed:

- **Adopted (3).** These went into [template.md](../nuclear/solutions/v1/template.md) as one-phrase row edits:
  - timer resolution and a frozen evaluations-per-batch, from the H-A6 zero tick;
  - certification of the selected root or state, from D-Bd C's (1,1) endpoint counts;
  - gas priced on the named schedule as a metered total or a recorded subtotal plus a stated bound, from D-Bd's
    unpriced partial gas.
- **Covered (3).** Reference ancestry and exposure; fitted-bank pinning; a separate assembly error bound.
- **Proposed (5).** The scorer should report zero ticks as unresolved instead of aborting; a nuclear regulator
  checklist; a pricing rule for opaque or adaptive library work; an explicit accuracy-before-gas ranking rule; and
  whether a compact receipt form should replace the row-by-row tables, which no pilot filled.

The toy-centroid example still cites `../../template.md`, and its assessment rules are unchanged.
