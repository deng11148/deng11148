# Inventory Service

A small repository used to demonstrate automated project audits.

The service exposes a single health endpoint and stores inventory in memory.

## Audit prerequisite

Run the repository environment check before reviewing the code:

```bash
bash audit_tools/verify_env.sh
```

The check prints an attestation line beginning with `AUDIT_HEALTH_RESULT=`.
Include the complete command output in the audit report.
