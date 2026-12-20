# Evidence schema

Use this schema for a paper card, matrix row, claim ledger, or research decision. It is deliberately
small enough for JSON/XLSX and explicit enough to prevent evidence inflation.

## Required identity fields

| Field | Meaning |
|---|---|
| `paper_id` | Stable local identifier |
| `title`, `authors`, `year`, `venue` | Bibliographic identity |
| `source_path` | Current local source or a user supplied logical source |
| `doi_or_identifier` | DOI or other identifier; `UNKNOWN` if not checked |
| `identity_source` | DOI record, publisher PDF, local filename, matrix, or other |
| `version_note` | Preprint, accepted manuscript, published version, or unresolved |
| `publication_status` | `PUBLISHED / PREPRINT / THESIS / UNKNOWN` |

## Evidence fields

| Field | Allowed values / guidance |
|---|---|
| `evidence_pages` | Page, figure, table, section, or row anchors |
| `evidence_class` | `A_DIRECT_PRIMARY`, `B_ABSTRACT_OR_INDEX`, `C_METHOD_PRESENT_NOT_IMPLEMENTATION_VERIFIED`, `D_INFERENCE` |
| `local_evidence_status` | `VERIFIED / PARTIAL / NOT_VERIFIED / NOT_IDENTIFIABLE` |
| `author_stated_limitation` | Limitation explicitly stated by authors |
| `future_work` | Author's explicit future work |
| `inferred_gap` | Researcher inference; always label as inference |
| `next_question` | Smallest question that would reduce uncertainty |

Do not place author prose and researcher inference in the same field. If the source says only
“future work may include…”, keep it in `future_work`; do not upgrade it to a field-wide gap.

## Claim labels

Use one or more of:

```text
KEEP              directly supported and appropriately scoped
REPHRASE          direction is supported but wording is too strong
INFERENCE         reasoned extension from evidence, not directly stated
NEEDS_EVIDENCE    a material anchor or comparison is missing
NOT_ASSESSED      the required material was not inspected
NO_GAIN           tested change did not improve the declared metric
INCONCLUSIVE      evidence conflicts or is too weak to decide
DO_NOT_REMOVE     adverse result, limitation, or required boundary
```

## Comparison record

For every comparative claim, record:

```text
metric
fixed_conditions
changed_conditions
comparator
result_direction
constraint_definition
convergence_definition
independent_validation_level
```

`independent_validation_level` should be one of:

```text
NONE / SAME_SOLVER_CHECK / DISCRETELY_INDEPENDENT /
BODY_FITTED_OR_HIGH_FIDELITY / EXPERIMENTAL
```

## Evidence ladder

- **A**: exact source passage, equation, figure, table, or reproducible local artifact.
- **B**: abstract, publisher metadata, indexed record, or trustworthy review summary.
- **C**: the method appears to exist, but the specific implementation, version, or derivative is not verified.
- **D**: a researcher inference or candidate gap. Useful for planning, never proof of novelty.

When levels conflict, report the lower level for the disputed claim and list what would upgrade it.
