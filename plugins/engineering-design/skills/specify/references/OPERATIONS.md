# Operational readiness

Use this guidance when a change materially affects deployment, failure handling, recovery or service levels.

1. Identify the degraded state and who is affected. Agree the expected response, signals that an operator can act on, and any applicable service objective and measurement conditions. Link the operational requirement or service contract that applies.
2. Identify the prerequisite for a safe transition, the agreed trigger for stopping or rolling back, and the recovery action or forward fix. Refer an unstated trigger or recovery decision to its owner. For persisted data or multiple deployed versions, check whether recovery remains possible after activation.
3. Separate evidence available before acceptance from evidence that requires observing a deployment. Record what was observed in the examined environment. Where a later observation is required, identify its owner, timing and decision. Leave any acceptance criterion that lacks required evidence unverified.

A reader migration shows the pattern. Before accepting it, exercise recovery against representative stored data and confirm in the candidate environment that the failure signal tells an operator what to do. If the rollout requires production observation, assign the operator to observe the error rate over the agreed window and apply the recorded recovery decision at the agreed threshold.
