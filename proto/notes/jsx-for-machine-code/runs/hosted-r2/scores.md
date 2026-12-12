# Scores: hosted-r2, each answer under its own run's rules

Cell = answers that passed the scripted transcript (`task`) / answers. 4 tasks x 3 samples per model and notation.

| model | params | indent | xml | sexp | rows | json | all |
|---|---|---|---|---|---|---|---|
| claude-haiku-4-5-20251001 | hosted | 3/4 | 2/4 | 4/4 | 3/4 | 4/4 | 16/20 |
| ALL |  | 3/4 | 2/4 | 4/4 | 3/4 | 4/4 | 16/20 |

## Highest rung reached, per notation (all models)

| notation | none | parsed | vocab | wired | accepted | task |
|---|---|---|---|---|---|---|
| indent | 0 | 1 | 0 | 0 | 0 | 3 |
| xml | 0 | 2 | 0 | 0 | 0 | 2 |
| sexp | 0 | 0 | 0 | 0 | 0 | 4 |
| rows | 0 | 1 | 0 | 0 | 0 | 3 |
| json | 0 | 0 | 0 | 0 | 0 | 4 |

## Per task (all models)

| task | indent | xml | sexp | rows | json |
|---|---|---|---|---|---|
| counter | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| login | 1/1 | 1/1 | 1/1 | 1/1 | 1/1 |
| todo | 0/1 | 0/1 | 1/1 | 0/1 | 1/1 |
| settings | 1/1 | 0/1 | 1/1 | 1/1 | 1/1 |

## Why answers stopped (first 60 chars of the reason, most common)

- **indent**: `malformed action "set newItem = ''"` x1
- **xml**: `malformed action "set newItem = ''"` x1; `group takes no attribute 'title'` x1
- **sexp**: 
- **rows**: `malformed action "set newItem = ''"` x1
- **json**: 

Broken laws among accepted answers: none
