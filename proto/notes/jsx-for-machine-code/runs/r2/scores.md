# Scores: r2, each answer under its own run's rules

Cell = answers that passed the scripted transcript (`task`) / answers. 4 tasks x 3 samples per model and notation.

| model | params | indent | xml | sexp | rows | json | all |
|---|---|---|---|---|---|---|---|
| gemma3-270m | 270M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| llama3.2-1b | 1.24B | 0/12 | 1/12 | 0/12 | 0/12 | 1/12 | 2/60 |
| qwen2.5-0.5b | 494M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| qwen2.5-1.5b | 1.54B | 3/12 | 4/12 | 4/12 | 5/12 | 3/12 | 19/60 |
| qwen3-0.6b | 596M | 0/12 | 1/12 | 0/12 | 0/12 | 3/12 | 4/60 |
| smollm2-1.7b | 1.71B | 3/12 | 2/12 | 0/12 | 0/12 | 0/12 | 5/60 |
| smollm2-360m | 360M | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 | 0/60 |
| ALL |  | 6/84 | 8/84 | 4/84 | 5/84 | 7/84 | 30/420 |

## Highest rung reached, per notation (all models)

| notation | none | parsed | vocab | wired | accepted | task |
|---|---|---|---|---|---|---|
| indent | 34 | 17 | 8 | 0 | 19 | 6 |
| xml | 22 | 33 | 2 | 0 | 19 | 8 |
| sexp | 55 | 14 | 2 | 0 | 9 | 4 |
| rows | 36 | 21 | 5 | 0 | 17 | 5 |
| json | 37 | 25 | 5 | 0 | 10 | 7 |

## Per task (all models)

| task | indent | xml | sexp | rows | json |
|---|---|---|---|---|---|
| counter | 4/21 | 6/21 | 3/21 | 3/21 | 5/21 |
| login | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 |
| todo | 0/21 | 0/21 | 0/21 | 0/21 | 0/21 |
| settings | 2/21 | 2/21 | 1/21 | 2/21 | 2/21 |

## Why answers stopped (first 60 chars of the reason, most common)

- **indent**: `first line must be: app "Title"` x20; `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x10; `no switch/checkbox labelled /dark/` x3; `text right after a closing quote: "import React, { useState ` x3; `no textfield labelled /./` x2; `button 'Log in' has no press` x2
- **xml**: `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x9; `xml: syntax error: line 1, column 0` x7; `no textfield labelled /user|name|login|email/` x5; `xml: junk after document element: line 2, column 0` x2; `xml: not well-formed (invalid token): line 5, column 46` x2; `no text matching ('true|on|yes', '(?<![\\d.])30(?![\\d])', '` x2
- **sexp**: `sexp: text after the top form` x24; `sexp: missing )` x22; `sexp: unexpected end` x4; `no switch/checkbox labelled /dark/` x2; `sexp: stray 'press,'` x1; `sexp: stray 'num'` x1
- **rows**: `parent 0 not defined before row 1` x5; `stray token 'by' after label` x4; `no textfield labelled /user|name|login|email/` x4; `no switch/checkbox labelled /dark/` x4; `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x4; `rows: first root must be app` x2
- **json**: `json: Expecting value: line 1 column 1 (char 0)` x13; `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x5; `json: Expecting property name enclosed in double quotes: lin` x4; `json: Extra data: line 1 column 62 (char 61)` x2; `text takes no attribute 'bind'` x2; `json: Expecting value: line 2 column 1 (char 1)` x2

Broken laws among accepted answers: {'L3 a password field is secure': 1}
