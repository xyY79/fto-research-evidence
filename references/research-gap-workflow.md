# Research gap and study design workflow

Use this reference to turn the current literature map into a bounded research problem. The output
must be testable and falsifiable; it is not a novelty certificate.

## Four evidence buckets

1. **Direct evidence**: the current corpus or local implementation directly demonstrates the
   phenomenon under a named setup.
2. **Transferable neighboring evidence**: a related model, Reynolds number, physics, or optimizer
   provides a reason to test transfer, but not proof of equivalence.
3. **Candidate gap**: a plausible missing combination, explicitly marked `INFERRED_GAP`.
4. **Unverified**: a claim that needs a paper, version, implementation, or independent check.

## Research question template

```text
Under [fixed geometry and physical model],
does [one controlled method change]
change [declared metric or design decision]
while preserving [constraints, budget, and convergence definition],
and does the effect survive [independent validation level]?
```

Prefer one causal change per experiment. For the user's current line, candidate changes include
filter radius field, projection derivative, wall treatment, turbulence closure, material penalty,
or adjoint implementation, but do not combine them in the first causal test.

## Minimum study package

- frozen baseline and exact source identity;
- one primary design objective and explicit constraints;
- one fixed comparison budget;
- feasibility and convergence definitions;
- primal/adjoint or sensitivity gate before optimization comparisons;
- at least one negative or no-gain outcome retained;
- independent reference check when the claim concerns physical topology or performance;
- checkpoint with attempts, failures, budget and next executable step.

## Stop conditions

Stop a branch when the declared budget is exhausted, the required evidence cannot be obtained
legally, or a required gate fails after the bounded recovery attempts. Record the reason and keep
other independent branches alive. Do not relax the physics or redefine the metric after seeing the
result.

## Suggested output

```text
Research question
Why the corpus supports testing it
What is only inferred
Frozen baseline
Single controlled change
Metrics and constraints
Primal/adjoint gates
Independent validation
Budget and stop conditions
Possible outcomes: PASS / NO_GAIN / FAIL / INCONCLUSIVE
```
