# Security design and evidence

Use this guidance for changes to a trust boundary, permission decision, sensitive-data flow or security control.

1. Identify the asset and the permitted actors and actions. Identify where data or authority crosses a boundary. Walk a representative allowed operation, a denied operation and the failure of a dependency that the control relies on.
2. State the expected control and its owner. Specify denial, safe failure and any necessary audit behaviour. Link the repository’s adopted standards. Cite the specific version and control identifier when using OWASP ASVS or an equivalent standard.
3. Choose evidence at a seam that exercises the control against representative identities and data. A typical check verifies that a caller from another tenant does not receive a private result and that the denial is recorded without exposing sensitive information. Use sanitised fixtures and evidence.
