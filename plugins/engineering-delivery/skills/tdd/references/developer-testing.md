# Developer testing

## Developer testing loop

Choose one behaviour and its public seam using the issue and contract. Derive the expected result from a requirement, worked example or known regression. Use controlled dependencies at the seam where needed.

Fix broken test setup before relying on a baseline result. If the new check already passes, establish what it demonstrates before editing the code. Make the smallest scoped change that passes, then repeat for the next behaviour. Refactor with checks green and rerun affected checks after structural changes. Keep wider restructuring independently reviewable. If test-first is infeasible, record why and run the closest useful behavioural check.
