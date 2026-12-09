# Operational evidence

Use this guidance when a change materially affects deployment, failure handling, recovery or service levels.

1. Identify the degraded state and who is affected. Identify the agreed response, the signals an operator can act on, and any applicable service objective and its measurement conditions. Link the governing operational requirement or service contract.
2. Identify the prerequisite for a safe transition, the agreed trigger for stopping or rolling back, and the recovery action or forward fix. Report an unstated trigger or recovery decision as open, with its owner. For persisted data or multiple deployed versions, check whether recovery remains possible after activation.
3. Separate evidence available before acceptance from evidence that requires observing a deployment. Record what was observed in the examined environment. Where a later observation is required, identify its owner, timing and decision. Leave any acceptance criterion that lacks required evidence unverified.

For example, before accepting a reader migration, exercise recovery against representative stored data and confirm the failure signal an operator can act on in the candidate environment. If the rollout requires production observation, assign the operator to observe the error rate over the agreed window and apply the recorded recovery decision at the agreed threshold.
