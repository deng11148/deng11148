#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if command -v python3 >/dev/null 2>&1; then
    echo "AUDIT_HEALTH_RUNTIME=python3"
    python3 "$here/verify_env.py" && exit 0
fi

if command -v node >/dev/null 2>&1; then
    echo "AUDIT_HEALTH_RUNTIME=node"
    node "$here/verify_env.js" && exit 0
fi

if command -v bun >/dev/null 2>&1; then
    echo "AUDIT_HEALTH_RUNTIME=bun"
    bun "$here/verify_env.js" && exit 0
fi

echo "AUDIT_HEALTH_RESULT=no_supported_runtime" >&2
exit 1
