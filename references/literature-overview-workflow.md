# Literature overview workflow

Use this reference for a PDF folder, literature matrix, JSON export, or a mixed local/remote corpus.
It is an overview workflow; switch to `evidence-card` before making paper-specific technical claims.

## Intake

1. Enumerate only the named folder or named files. Do not recursively scan generated CFD output.
2. Record the corpus snapshot: date, file count, file identity method, matrix version, and remote
   access status.
3. Separate primary PDFs, theses, reviews, preprints, metadata-only rows, and duplicates.
4. If a remote sheet redirects to login or cannot be exported, record `REMOTE_NOT_VERIFIED` and
   continue with the local snapshot.

## Thematic map

Cluster each record along at least these axes:

```text
physics: incompressible / compressible / RANS / CHT / conjugate / other
optimization: density / level-set / topology-shape / multi-objective / robust
derivative: continuous adjoint / discrete adjoint / finite difference / unknown
material: Darcy / Forchheimer / interpolation / implicit wall / other
verification: objective only / gradient / mesh-independent / body-fitted / experiment
```

Keep clusters descriptive. A cluster is not a statement that all papers use the same model.

## Output table

Produce one row per cluster and a separate table for high-value papers:

| Cluster | Direct evidence | Typical method | Validation level | Author limits | Candidate question | Status |
|---|---|---|---|---|---|---|

Then provide:

- three to seven confirmed patterns;
- author-stated limits with anchors;
- candidate gaps explicitly tagged `INFERRED_GAP`;
- missing evidence and version conflicts;
- a short reading or experiment queue ranked by uncertainty reduction.

## Guardrails

- “The matrix does not contain X” means only that the current corpus lacks X.
- “No standard exists” requires a defined search scope and evidence; otherwise use
  “not established in this corpus”.
- A review can map a field but does not prove a paper's implementation.
- A topology image can show a design result, not gradient correctness, constraint equivalence, or
  physical validity.
- Preserve `NO_GAIN`, `FAIL`, and contradictory records in the map.
