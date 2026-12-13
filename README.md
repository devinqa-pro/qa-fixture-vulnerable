# Security scan QA fixture

This synthetic project is a **safe scan baseline**, not a deliberately exploitable application. Nothing is deployed or externally reachable. It demonstrates defensive filtering of sensitive fields from structured QA records. No secrets or production data are included.

Run `python -m unittest discover -s tests` from this directory. The fixture can exercise the scan flow, but no positive vulnerability result is expected solely from its source.
