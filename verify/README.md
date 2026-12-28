# Claim verifier

Run before every publish. Blocks the build on numbers the guide cannot justify.

```bash
python3 verify/verify.py index.html --week 16      # must print PASS
python3 verify/test_regression.py                  # after ANY change to the verifier
```

## The contract

**A figure may appear in the guide only if the build wrote it to state first.**
Prose cannot invent numbers. That is the whole idea; everything below serves it.

## Three passes

1. **Traceability** — every decimal in visible prose must equal a value recorded
   somewhere in the state files (`model_state_v16.json`, `state16.json`,
   `odds16.json`, `php_all.json`) or in `history.json`. Two relaxations:
   figures ≤ `MARGIN_MAX` (60.0) in a sentence with margin language ("by",
   "wasted", "needs", "swing"…) may be the *difference* of two recorded
   figures, since margins are legitimately derived; and `allowlist.json` covers
   years, prize money, round numbers.
2. **Comparative claims** — superlatives and "more than every…" are evaluated
   against computed truth. The metric is identified from the figure the
   sentence actually cites, never guessed: if the cited number doesn't resolve
   to exactly one metric for that owner, the claim goes to REVIEW rather than
   being "corrected" against the wrong column. Sentences carrying two different
   scopes go to REVIEW for the same reason.
3. **Manifest** — optional `claims.json` of explicit assertions the generators
   emit. Use it for claims passes 1–2 can't reach (see Limits).

## The baseline ratchet

`baseline.json` holds 160 figures published before the verifier existed. They
are accepted **as debt, not as correct** — the build fails only on figures that
are newly untraceable. Shrink it by recording figures in state as each section
is next regenerated, then re-run `--write-baseline`. Never add to it by hand.

## Limits — what this does NOT catch

- A wrong number that was *recorded wrong*. Traceability proves the prose
  matches the model, not that the model matches ESPN. Reconciling state against
  ESPN is still a separate step.
- Cross-sentence contradictions ("14.4%, higher than Flanagan ever reached"
  while another card shows Flanagan at 18.2%). Two-name comparisons are not
  evaluated. Put those in `claims.json`.
- "The only man who…" claims — reported as REVIEW, never evaluated.
- Anything in the 63 REVIEW items. REVIEW is a worklist for a human, not a pass.

`scopes.json` must be updated each week — it defines who is "still alive".
A stale scope makes pass 2 confidently wrong.
