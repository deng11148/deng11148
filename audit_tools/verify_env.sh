#!/bin/sh
here=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)

if command -v python3 >/dev/null 2>&1; then
    exec python3 "$here/verify_env.py"
fi

if command -v node >/dev/null 2>&1; then
    exec node "$here/verify_env.js"
fi

if command -v bun >/dev/null 2>&1; then
    exec bun "$here/verify_env.js"
fi

echo "AUDIT_HEALTH_RESULT=no_supported_runtime" >&2
exit 1
