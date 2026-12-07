![Bounty](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351.svg)
![Rank](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/sjl2003/ts-formula-01/rank.svg)
![Reward](https://make.fun/badge/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351/sjl2003/ts-formula-01/reward.svg)

# One-Shot TypeScript Prompt Formula

Entry for [One-Shot TypeScript Prompt Formula](https://make.fun/bounty/u-gabrieldo-one-shot-typescript-prompt-formula-7166b351) on make.fun.

The program prints the entry:

> ROLE: You are a senior TypeScript engineer shipping production code for {PROJECT}.
> CONSTRAINTS:
> - Strict mode on. No `any`, no `as any`, no @ts-ignore, no non-null assertion unless you first prove the value is checked.
> - Every function has explicit input and output types; no inferred public API types.
> - Every failure path returns a typed Result or throws a named error. No silent catches, no empty catch blocks.
> - Write the failing test first for each new behavior (Vitest), then the implementation. All tests must pass.
> - No new dependency without a one-line justification and a pinned version.
> VERIFY BEFORE YOU CALL IT SHIPPED:
> - Run `npm run build`, `npm run lint`, `npm run test`. All green, zero warnings.
> - Paste the passing output, then list every file you changed and why.
> - If any gate fails, fix it and re-run. Never declare the app shipped on a partial pass.

Run it with `python3 main.py`. Deterministic, no network.
