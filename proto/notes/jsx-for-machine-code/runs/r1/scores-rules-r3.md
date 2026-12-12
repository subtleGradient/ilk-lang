# Scores: r1, checker rules r3

Cell = answers that passed the scripted transcript (`task`) / answers. 4 tasks x 3 samples per model and notation.

| model | params | indent | xml | sexp | rows | json | all |
|---|---|---|---|---|---|---|---|
| gemma3-270m | 270M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| llama3.2-1b | 1.24B | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| qwen2.5-0.5b | 494M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| qwen2.5-1.5b | 1.54B | 2/12 | 5/12 | 5/12 | 1/12 | 1/12 | 14/60 |
| qwen3-0.6b | 596M | 0/12 | 2/12 | 1/12 | 0/12 | 0/12 | 3/60 |
| smollm2-1.7b | 1.71B | 1/12 | 1/12 | 0/12 | 1/12 | 0/12 | 3/60 |
| smollm2-360m | 360M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| ALL |  | 3/84 | 8/84 | 6/84 | 2/84 | 1/84 | 20/420 |

## Highest rung reached, per notation (all models)

| notation | none | parsed | vocab | wired | accepted | task |
|---|---|---|---|---|---|---|
| indent | 43 | 15 | 16 | 0 | 7 | 3 |
| xml | 27 | 35 | 6 | 0 | 8 | 8 |
| sexp | 42 | 16 | 5 | 0 | 15 | 6 |
| rows | 38 | 20 | 11 | 0 | 13 | 2 |
| json | 39 | 38 | 2 | 0 | 4 | 1 |

## Per task (all models)

| task | indent | xml | sexp | rows | json |
|---|---|---|---|---|---|
| counter | 1/21 | 5/21 | 4/21 | 1/21 | 0/21 |
| login | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 |
| todo | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 |
| settings | 2/21 | 3/21 | 2/21 | 1/21 | 1/21 |

## Why answers stopped (first 60 chars of the reason, most common)

- **indent**: `stray token 'text' after label` x12; `stray token '=' after label` x3; `no list labelled /.*/` x3; `no textfield labelled /user|name|login|email/` x2; `select 'Language' needs bind=` x2; `stray token 'set count = count + 1; set initial = count' aft` x1
- **xml**: `xml: syntax error: line 1, column 0` x6; `no switch/checkbox labelled /dark/` x3; `xml: not well-formed (invalid token): line 2, column 14` x3; `select cannot have children; unknown role 'option'; unknown ` x3; `no button labelled /add/` x2; `text takes no attribute 'bind'; set shown = "Welcome, " + us` x2
- **sexp**: `sexp: text after the top form` x24; `sexp: missing )` x6; `no textfield labelled /pass/` x5; `no button labelled /^\s*(-|−|-1|minus|dec\w*|sub\w*)\s*$/` x2; `no switch/checkbox labelled /dark/` x2; `unknown state type 'hidden'` x2
- **rows**: `row needs: ID PARENT ROLE: 'class App:'` x5; `no textfield labelled /pass/` x3; `set shown = shown + 1: 'shown' is not declared num; set show` x3; `row needs: ID PARENT ROLE: 'import re'` x2; `no button labelled /add/` x2; `duplicate id 0` x2
- **json**: `json: Expecting value: line 1 column 1 (char 0)` x12; `json: Expecting property name enclosed in double quotes: lin` x6; `unknown state type 'button'; unknown state type 'button'; un` x4; `json: TypeError: string indices must be integers, not 'str'` x3; `json: needs {"title", "state", "ui"}` x3; `json: Extra data: line 13 column 1 (char 632)` x2

Broken laws among accepted answers: {'L3 a password field is secure': 4, 'L2 labels are unique per role': 1}
