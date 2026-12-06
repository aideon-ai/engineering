# Developer testing

## Developer testing loop

Choose one behaviour and its public seam using the issue and contract. Derive the expected result from a requirement, worked example or known regression. Use controlled dependencies at the seam where needed.

Fix broken test setup before relying on a baseline result. If the new check already passes, establish what it demonstrates before editing the code. Make the smallest scoped change that passes, then repeat for the next behaviour. Refactor with checks green and rerun affected checks after structural changes. Keep wider restructuring independently reviewable. If test-first is infeasible, record why and run the closest useful behavioural check.

## Developer evidence

Supply scoped checks and results with the change. Record the examined commit, the relevant receiving revision where needed, the environment, the command or check link and the observed result. Be explicit about which criteria pass, fail or remain unchecked.

When the head, base, contract, requirement or relevant environment changes, determine what the change invalidates and refresh the affected checks before handing off.
