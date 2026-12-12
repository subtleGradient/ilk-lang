# Scores: r4, each answer under its own run's rules

Cell = answers that passed the scripted transcript (`task`) / answers. 4 tasks x 3 samples per model and notation.

| model | params | indent | xml | sexp | rows | json | all |
|---|---|---|---|---|---|---|---|
| llama3.2-1b | 1.24B | 1/12 | 1/12 | 0/12 | 1/12 | 0/12 | 3/60 |
| qwen2.5-1.5b | 1.54B | 6/12 | 6/12 | 5/12 | 5/12 | 3/12 | 25/60 |
| qwen3-0.6b | 596M | 2/12 | 3/12 | 2/12 | 0/12 | 2/12 | 9/60 |
| smollm2-1.7b | 1.71B | 2/12 | 2/12 | 2/12 | 2/12 | 0/12 | 8/60 |
| ALL |  | 11/48 | 12/48 | 9/48 | 8/48 | 5/48 | 45/240 |

## Highest rung reached, per notation (all models)

| notation | none | parsed | vocab | wired | accepted | task |
|---|---|---|---|---|---|---|
| indent | 8 | 15 | 4 | 0 | 10 | 11 |
| xml | 7 | 19 | 1 | 0 | 9 | 12 |
| sexp | 19 | 12 | 2 | 0 | 6 | 9 |
| rows | 10 | 23 | 2 | 0 | 5 | 8 |
| json | 11 | 21 | 3 | 0 | 8 | 5 |

## Per task (all models)

| task | indent | xml | sexp | rows | json |
|---|---|---|---|---|---|
| counter | 5/12 | 6/12 | 5/12 | 6/12 | 2/12 |
| login | 0/12 | 0/12 | 0/12 | 0/12 | 0/12 |
| todo | 1/12 | 1/12 | 0/12 | 0/12 | 1/12 |
| settings | 5/12 | 5/12 | 4/12 | 2/12 | 2/12 |

## Why answers stopped (first 60 chars of the reason, most common)

- **indent**: `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x3; `no textfield labelled /pass/` x3; `stray token 'in' after label` x2; `unknown action 'remove selected item'; textfield 'New Item' ` x2; `list is [], want ['milk', 'eggs']` x2; `text right after a closing quote: '<app "My app">'` x1
- **xml**: `unknown action 'show "Welcome, {username}"'` x4; `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x3; `no text matching ('true|on|yes', '(?<![\\d.])30(?![\\d])', '` x2; `list is [], want ['milk', 'eggs']` x2; `xml: junk after document element: line 10, column 0` x1; `unknown action 'reset count'` x1
- **sexp**: `sexp: text after the top form` x16; `sexp: missing )` x3; `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x2; `malformed action 'add new-item to list'; list takes no attri` x2; `switch takes no attribute 'on'; switch takes no attribute 'o` x1; `unknown action 'show "Welcome, " + username'` x1
- **rows**: `parent 0 not defined before row 1` x2; `unknown action 'showWelcome'` x2; `set count = count + 1: 'count' is not declared num; set coun` x1; `stray token '(' after label` x1; `stray token 'in' after label` x1; `text right after a closing quote: "import React, { useState,` x1
- **json**: `no button labelled /^\s*(\+|\+1|plus|inc\w*|add)\s*$/` x4; `text takes no attribute 'bind'` x2; `button '+' has no press; button '-' has no press; button 'Re` x2; `unknown action 'reset count'` x1; `unknown role 'counter'; unknown action 'reset count'; unknow` x1; `json: Expecting ',' delimiter: line 11 column 3 (char 452)` x1

Broken laws among accepted answers: {'L2 labels are unique per role': 4}
