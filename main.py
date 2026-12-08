#!/usr/bin/env python3
"""One-Shot TypeScript Prompt Formula.

Writes a reusable prompt formula to /output/entry.txt: the text a
developer pastes to an AI coding agent to produce a clean, zero-bug
TypeScript app in a single pass. It sets the role, concrete engineering
constraints, self-verification, and the proof required before the app
may be called shipped, and stays adaptable through placeholders.
"""

import os

def build_entry() -> str:
    """Assemble the formula from its four load-bearing blocks."""
    role = (
        "You are a senior staff TypeScript engineer building {APP_NAME} "
        "({STACK}) to deliver {FEATURE}."
    )
    constraints = (
        "Rules: strict mode on, no any, no unknown casts, no @ts-ignore, "
        "no non-null assertions; every function has explicit return types; "
        "every fallible call returns Result<T, E> or throws a typed error "
        "handled at the boundary; no silent catch, no TODO, no placeholder "
        "data. Structure: src/ by feature, pure functions first, one "
        "component per file, no file over 250 lines."
    )
    tests = (
        "Tests: vitest unit tests for every public function and edge case, "
        "plus one happy-path e2e smoke test."
    )
    proof = (
        "Before you call it shipped, run npm run typecheck, npm run lint "
        "and npm test from a clean checkout, fix every failure, then paste "
        "the full green output, a file list, and the three riskiest "
        "assumptions you verified. If any requirement is ambiguous, pick "
        "the simplest reading, implement it, and list the assumption."
    )
    return " ".join([role, constraints, tests, proof])


ENTRY = build_entry()


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
