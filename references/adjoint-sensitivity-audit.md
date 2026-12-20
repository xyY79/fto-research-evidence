# Adjoint and sensitivity audit

Use this reference when the user asks whether a gradient, adjoint, or sensitivity result is
trustworthy. Treat the audit as a chain: a valid transpose identity alone is not a physical
gradient validation.

## Audit table

| Layer | Questions | Minimum evidence |
|---|---|---|
| State equations | Which primal equations, closure, material model, and source terms are active? | Equation/model identity and implementation location |
| Discretization | Is the adjoint derived from the same discrete operator as the primal? | Discrete operator or a documented equivalence |
| Objective | What is integrated, where, with what sign and weighting? | Definition, units, boundary/volume scope |
| Constraints | What is constrained, normalized, and multiplied by which multiplier? | Exact definition and feasibility tolerance |
| Design map | How does design variable enter material, porosity, source, geometry, or wall? | Code/equation path |
| Filter/projection | Are filter, projection, clipping, and chain derivatives included? | Derivative chain and boundary treatment |
| Turbulence/thermal | Are RANS closure, wall treatment, temperature properties, and CHT coupling differentiated? | Model-specific derivative evidence |
| Linear solve | Are residual, Jacobian, transpose, preconditioner and convergence conventions explicit? | Solver/log evidence; do not substitute solver metadata for physics |
| Gradient test | Is there an independent FD, Taylor, or complex-step check over multiple perturbations? | Error table, perturbation sizes, slope or ratio |
| Optimization | Are moving limits, multipliers, regularization and optimizer state controlled? | Iteration records and fixed comparison budget |
| Independent validation | Is the optimized design checked in an independent or higher-fidelity representation? | Mesh/model/experiment identity |

## Verdict semantics

- `PASS`: every declared gate has evidence at the requested level.
- `PARTIAL`: some layers pass, but one or more declared layers are unverified.
- `FAIL`: a required layer contradicts the claim or a declared test fails.
- `NOT_ASSESSED`: the necessary material was not inspected.
- `INCONCLUSIVE`: evidence is present but conflicting or insufficient.

## Frequent false positives

- `A^T`/transpose consistency without a physical residual/Jacobian derivation.
- A relaxed SIMPLE matrix treated as the exact nonlinear Jacobian.
- A forward smoke run treated as adjoint or optimization validation.
- A saved pressure-corrected flux treated as `fvc::flux(U)` without checking its definition.
- A gradient ranking treated as the material selected by a constrained optimizer.
- A converged optimizer log treated as independent physical validation.

## Minimum gradient report

For each checked component include:

```text
component, base_value, perturbation, fd_value, adjoint_value,
relative_error, sign_convention, residual_definition,
mesh_or_discretization, solver_tolerance, status
```

If only one perturbation or a tautological identity is available, label the result
`NEEDS_EVIDENCE` or `INCONCLUSIVE`, not `PASS`.
