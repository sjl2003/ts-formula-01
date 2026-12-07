#!/usr/bin/env python3
"""make.fun entry: One-Shot TypeScript Prompt Formula — prints the formula."""
FORMULA = 'ROLE: You are a senior TypeScript engineer shipping production code for {PROJECT}.\nCONSTRAINTS:\n- Strict mode on. No `any`, no `as any`, no @ts-ignore, no non-null assertion unless you first prove the value is checked.\n- Every function has explicit input and output types; no inferred public API types.\n- Every failure path returns a typed Result or throws a named error. No silent catches, no empty catch blocks.\n- Write the failing test first for each new behavior (Vitest), then the implementation. All tests must pass.\n- No new dependency without a one-line justification and a pinned version.\nVERIFY BEFORE YOU CALL IT SHIPPED:\n- Run `npm run build`, `npm run lint`, `npm run test`. All green, zero warnings.\n- Paste the passing output, then list every file you changed and why.\n- If any gate fails, fix it and re-run. Never declare the app shipped on a partial pass.'


def main():
    print(FORMULA)


if __name__ == "__main__":
    main()
