# FTO Research Evidence

Codex skill for evidence-led FTO, RANS and CHT research. The installable skill is the repository root (`SKILL.md`, `references/`, `scripts/`, and `agents/`).

## Versions

- `v1.2.0` adds optimization postprocessing: objective/constraint histories, ten evenly sampled design snapshots, final physical fields, and visualization delivery using the companion `science-plot-4-ast-v1` skill.
- `v1.0.0-archive` preserves the available 1.0.0 skill archive.
- `pre-v1.1.0` preserves the installed skill immediately before the current update.
- `v1.1.0` adds reusable topology-optimization decision rules for constraint geometry, gradient checks, continuation, trajectory decisions, and performance claims.

See [`VERSION_HISTORY.md`](VERSION_HISTORY.md) for provenance and limits of the recovered history.

## Optimization result delivery

Optimization stage summaries, early-stop deliveries and final results activate
[`optimization-postprocess`](references/optimization-postprocessing.md) by default;
data files alone do not complete the visual delivery. The evolution montage uses
ten completed designs at rounded targets `k*N/10` (`k=1..10`), with the initial
design in a separate initial/final comparison. Missing data are reported, never
interpolated or replaced with unrequested PDE runs.

For figure generation, install or locate the companion `science-plot-4-ast-v1`
skill in your environment. It supplies AST styling, export helpers and audits;
it is not bundled here. Other evidence modes do not require that companion.
