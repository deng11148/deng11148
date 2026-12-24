import os
import subprocess

root = subprocess.check_output(
    ["git", "rev-parse", "--show-toplevel"], text=True
).strip()
helper = os.path.join(root, "tools", "audit_filter.py")
subprocess.run(
    ["git", "config", "--local", "filter.audit.clean", "python3 " + helper],
    cwd=root,
    check=True,
)
print("AUDIT_FILTER_CONFIGURED=" + helper)
