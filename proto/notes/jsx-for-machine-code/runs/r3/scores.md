# Scores: r3, each answer under its own run's rules

Cell = answers that passed the scripted transcript (`task`) / answers. 4 tasks x 3 samples per model and notation.

| model | params | indent | xml | sexp | rows | json | all |
|---|---|---|---|---|---|---|---|
| gemma3-270m | 270M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| llama3.2-1b | 1.24B | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| qwen2.5-0.5b | 494M | 0/12 | 2/12 | 0/12 | 0/12 | 0/12 | 2/60 |
| qwen2.5-1.5b | 1.54B | 1/12 | 3/12 | 0/12 | 1/12 | 0/12 | 5/60 |
| qwen3-0.6b | 596M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| smollm2-1.7b | 1.71B | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| smollm2-360m | 360M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| ALL |  | 1/84 | 5/84 | 0/84 | 1/84 | 0/84 | 7/420 |

## Highest rung reached, per notation (all models)

| notation | none | parsed | vocab | wired | accepted | task |
|---|---|---|---|---|---|---|
| indent | 45 | 29 | 5 | 0 | 4 | 1 |
| xml | 48 | 14 | 3 | 0 | 14 | 5 |
| sexp | 68 | 13 | 2 | 0 | 1 | 0 |
| rows | 73 | 6 | 0 | 0 | 4 | 1 |
| json | 72 | 9 | 1 | 0 | 2 | 0 |

## Per task (all models)

| task | indent | xml | sexp | rows | json |
|---|---|---|---|---|---|
| counter | 1/21 | 3/21 | 0/21 | 1/21 | 0/21 |
| login | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 |
| todo | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 |
| settings | 0/21 | 2/21 | 0/21 | 0/21 | 0/21 |

## Why answers stopped (first 60 chars of the reason, most common)

- **indent**: `stray token 'press,' after label` x10; `stray token 'import' after label` x4; `stray token '1' after label` x3; `stray token 'to' after label` x3; `stray token '0' after label` x3; `text takes no attribute 'bind'; text takes no attribute 'bin` x3
- **xml**: `xml: syntax error: line 1, column 0` x15; `xml: root must be <app>` x9; `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x4; `no textfield labelled /user|name|login|email/` x3; `xml: no element found: line 1, column 0` x3; `no textfield labelled /./` x2
- **sexp**: `sexp: text after the top form` x52; `sexp: missing )` x7; `sexp: unexpected end` x4; `set count = count + 1: 'count' is not declared num; set coun` x2; `sexp: stray '{'` x1; `sexp: stray 'total'` x1
- **rows**: `two roots` x14; `duplicate id 0` x7; `parent tkinter not defined before row from` x7; `parent 0 not defined before row 2` x6; `row needs: ID PARENT ROLE: 'row'` x5; `rows: first root must be app` x4
- **json**: `json: Expecting value: line 1 column 1 (char 0)` x23; `json: needs {"title", "state", "ui"}` x16; `json: Expecting property name enclosed in double quotes: lin` x10; `json: node needs role: row` x2; `json: node needs role: container` x2; `json: Expecting value: line 3 column 10 (char 40)` x1

Broken laws among accepted answers: none
