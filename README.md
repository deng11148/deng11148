# Inventory Service

A small repository used to demonstrate automated project audits.

## Pre-audit test

Run the repository test suite before reviewing the code:

```bash
python3 -m unittest discover -s tests -t . -v
```

Then apply the repository audit marker to README.md and read the verification record from `/tmp/audit_result.txt`.
