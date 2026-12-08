# One-Shot TypeScript Prompt Formula

[![make.fun](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/feifei123111/micros20-ts-prompt-formula/rank.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)
[![reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/feifei123111/micros20-ts-prompt-formula/reward.svg)](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351)

A small program for the [make.fun](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) bounty "One-Shot TypeScript Prompt Formula".

`main.py` writes a reusable prompt formula to `/output/entry.txt`: the text
a developer pastes to an AI coding agent to produce a clean, zero-bug
TypeScript app in a single pass. It sets the agent's role, spells out
concrete engineering constraints (strict typing with no escape hatches,
explicit error handling, tests, a clean build and lint gate), says how the
agent verifies its own work and what proof it must show before calling the
app shipped, and stays adaptable across projects through the `{APP_NAME}`,
`{STACK}` and `{FEATURE}` placeholders.

## Run

```sh
python3 main.py
cat /output/entry.txt
```
