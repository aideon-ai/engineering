---
name: research
description: Investigate an engineering question against primary sources and leave a cited record that can support a decision.
license: MIT. See LICENSE.txt for the Engineering and AI Hero notices.
---

State the question and what the answer must help decide. Research it directly, or when authorised and supported, assign it to a separate session with that question and relevant source pointers.

Its job:

1. Investigate the question against **primary sources** (official docs, source code, specs, first-party APIs), not a secondary write-up of them. Follow every claim back to the source that owns it.
2. Write a single Markdown answer. Cite the primary source and applicable version or revision for each material factual claim. Distinguish source-backed facts, inference and remaining unknowns. State any condition the conclusion depends on alongside the conclusion. Where safety depends on a timing bound or other guarantee the source does not supply, leave the decision conditional. Explain how the findings bear on the decision.
3. Record the answer on the decision record that holds the question, with its sources and disposition, or link a durable Markdown artefact in the project's existing location. Link assets rather than pasting them into the record. When the answer changes a proposal, update the durable proposal against its named baseline. Current-state documentation changes travel with a change request and become authoritative on the receiving branch when merged. When no tracker item exists, return the answer to the requester and identify its location.
