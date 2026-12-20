# Research status, gates, and checkpoint

Use this reference whenever work spans multiple turns or contains execution, computation, or
validation. Keep the three statuses separate.

## Status fields

```json
{
  "EXECUTION_STATUS": "COMPLETE|PARTIAL|BLOCKED|NOT_STARTED",
  "SCIENTIFIC_GATE_STATUS": "PASS|PARTIAL|FAIL|NO_GAIN|INCONCLUSIVE|NOT_ASSESSED",
  "RESEARCH_GOAL_STATUS": "ACHIEVED|PARTIAL|FAIL|INCONCLUSIVE|NOT_ASSESSED",
  "budget": {
    "total": "declared amount or UNKNOWN",
    "used": "actual count or amount",
    "remaining": "actual remainder or UNKNOWN"
  },
  "retry_count": 0,
  "artifacts": [],
  "failures": [],
  "next_step": "",
  "blocker": ""
}
```

`COMPLETE` execution means the authorized steps ended. It does not imply that the scientific gate
or research goal passed.

## Checkpoint contents

Record:

- objective and acceptance criteria;
- completed, failed, and pending branches;
- budget total/used/remaining;
- retry count and bounded recovery rule;
- exact artifacts and evidence paths;
- current statuses above;
- next executable step;
- blocker and the minimum information needed to clear it.

## Evidence package

When handing off, include a compact manifest with:

```text
artifact, type, source_identity, hash_if_needed, evidence_scope, status
```

Do not replace a source artifact with a screenshot or a summary if the source can be preserved.
Do not claim a recovery point from chat history alone; recheck the actual files and process state.
