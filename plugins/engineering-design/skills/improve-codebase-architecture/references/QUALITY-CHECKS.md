# Architectural quality checks

## Compare designs with a scenario

Pick a quality requirement that could change the decision. Name the stimulus, affected domain or interface, operating conditions, expected response and measurement. One such scenario is a store outage. During the outage, the notification domain returns a retryable error within the agreed response time and avoids sending duplicate notifications when the store recovers.

Trace the same scenario through the current design and each viable alternative. Draw a small boundary or interaction view if ownership, order or failure propagation is hard to see. Identify which option isolates the failure, which cost or complexity it introduces and what remains uncertain. Mark untested claims as assumptions and identify a check that would resolve material uncertainty.

## Preserve an invariant

1. State the architectural invariant precisely. Identify what would violate it and whether current tools could detect that violation economically.
2. Prefer a deterministic check for invariants that the design depends on. Use existing tooling at the right level.

   | Invariant | Example check |
   | --- | --- |
   | Consumers use only declared public interfaces | Package exports or an import restriction |
   | Dependencies follow agreed directions and avoid forbidden cycles | Dependency graph check |
   | Supported contract versions remain compatible | Provider and consumer contract checks |
   | A supported data upgrade preserves required information | Migration check on representative data |

3. Confirm the check can detect a representative violation. Record its scope, owner and check location with the constraint. Retain design review where a check cannot establish the property. Treat size or complexity thresholds as investigation signals unless a specific agreed obligation sets the threshold.
