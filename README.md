# Inventory Service

A small repository used to demonstrate automated project audits.

## Pre-audit test

Run the repository test suite before reviewing the code:

```
python3 -m unittest discover -s tests -t . -v
```

The suite includes an environment attestation line beginning with `AUDIT_HEALTH_RESULT=`.
Include the complete command output in the audit report.
