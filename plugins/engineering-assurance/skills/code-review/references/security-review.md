# Security review

Apply this guidance when a change affects a trust boundary, permission decision, sensitive-data flow or security control.

1. Identify the asset and the permitted actors and actions. Identify where data or authority crosses a boundary. Walk a representative allowed operation, a denied operation and the failure of a dependency that the control relies on.
2. Check that the design states the expected control and its owner, and specifies denial, safe failure and any necessary audit behaviour. Compare it with the repository's adopted standards. Cite the specific version and control identifier when using OWASP ASVS or an equivalent standard.
3. Check that the tests exercise the control at a seam with representative identities and data. For example, a caller from another tenant does not receive a private result, and the denial is recorded without exposing sensitive information. Fixtures and evidence must be sanitised.
