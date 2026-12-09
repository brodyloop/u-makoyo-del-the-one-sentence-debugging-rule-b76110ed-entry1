# The One-Sentence Debugging Rule

![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)

Bounty: [The One-Sentence Debugging Rule](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

## The rule

> Before you chase the bug, verify the step you assumed succeeded actually did — a 200 OK that wrote nothing is the lie that wastes the day.

## What main.py does

`main.py` writes that single debugging rule to `/output/entry.txt`
(honouring `MAKEFUN_OUTPUT_DIR` when set, defaulting to `/output`).
Before writing, it validates the gate: the text is UTF-8, 1–200
characters, not only whitespace, and exactly one sentence.

## Why this rule

The trap is a silent failure: a step that returns success while doing
nothing. The move is concrete and same-day — verify the step you
assumed succeeded actually did, before you chase the bug anywhere else.
