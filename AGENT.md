# AGENT.md — u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a

## What this is

Entry for the make.fun competition "Funniest Sign on a Haunted Server Room Door"
(slug `u-eager-stork-81-9647-funniest-sign-on-a-haunted-ab1d019a`).
One-line text entry, judged pairwise by z-ai/glm-5.3-flash.

## The entry

`NOTICE: Dave haunts the incident bridge. Dead since 2011, 0 words spoken, still blamed in every postmortem.`

107 characters, one line, no trailing newline. The haunting is the incident
bridge / postmortem — 0 hits in the 200-entry field sample (no "postmortem",
no "incident bridge" anywhere in the sample titles).

## How it works

`main.py` (Python standard library only — `import os` only) writes the line
to `$MAKEFUN_OUTPUT_DIR/entry.txt` with no trailing newline, because the
gate counts the newline toward the 120-character limit.

## Run

```sh
MAKEFUN_OUTPUT_DIR=./output python3 main.py
```

## Rules an agent must respect

- Do not change the entry line without re-running the full test + saturation
  check recorded in `build-notes.md` (kept in the build dir, not the repo).
- The gate requires `/output/entry.txt` to be UTF-8 text of 1–120 characters,
  not only whitespace.
- Owner wallet (`.makefun/owner.json`): `6do8zGw4FPLCB1Cq44G8r8KwQccbhHUqtAptaRji6ALk`.
  Never substitute another wallet, and never add claim codes anywhere.
