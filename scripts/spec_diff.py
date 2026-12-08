"""What changed in the API between two versions of openapi/openapi.json, as a to-do list for the SDKs.

    python3 scripts/spec_diff.py                 # committed (HEAD) vs working tree
    python3 scripts/spec_diff.py old.json new.json
"""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
SPEC = "openapi/openapi.json"


def load(argv: list[str]) -> tuple[dict[str, Any], dict[str, Any]]:
    if len(argv) == 2:
        return json.loads(Path(argv[0]).read_text()), json.loads(Path(argv[1]).read_text())
    try:
        old = subprocess.run(["git", "show", f"HEAD:{SPEC}"], cwd=ROOT, check=True,
                             capture_output=True, text=True).stdout
    except subprocess.CalledProcessError:
        old = '{"paths": {}, "components": {"schemas": {}}}'
    return json.loads(old), json.loads((ROOT / SPEC).read_text())


def operations(spec: dict[str, Any]) -> dict[str, dict[str, Any]]:
    return {f"{m.upper()} {p}": op for p, ops in spec.get("paths", {}).items() for m, op in ops.items()}


def describe(schema: dict[str, Any]) -> str:
    options = schema.get("anyOf") or [schema]
    kinds = []
    for o in options:
        if "$ref" in o:
            kinds.append(o["$ref"].rsplit("/", 1)[1])
        elif o.get("type") == "array":
            kinds.append(f"[{describe(o.get('items', {}))}]")
        elif "enum" in o:
            kinds.append("|".join(map(str, o["enum"])))
        else:
            kinds.append(str(o.get("type", "?")))
    return " | ".join(kinds)


def main() -> None:
    old, new = load(sys.argv[1:])
    lines: list[str] = []

    old_ops, new_ops = operations(old), operations(new)
    for key in sorted(new_ops.keys() - old_ops.keys()):
        op = new_ops[key]
        lines.append(f"NEW ENDPOINT  {key}  operationId={op.get('operationId')}  -> add a method to python, typescript, go")
    for key in sorted(old_ops.keys() - new_ops.keys()):
        lines.append(f"REMOVED ENDPOINT  {key}  -> breaking: remove or deprecate the method")

    old_s = old.get("components", {}).get("schemas", {})
    new_s = new.get("components", {}).get("schemas", {})
    for name in sorted(new_s.keys() - old_s.keys()):
        lines.append(f"new type  {name}")
    for name in sorted(old_s.keys() - new_s.keys()):
        lines.append(f"removed type  {name}")
    for name in sorted(old_s.keys() & new_s.keys()):
        a, b = old_s[name].get("properties", {}), new_s[name].get("properties", {})
        ra, rb = set(old_s[name].get("required", [])), set(new_s[name].get("required", []))
        is_request = name.endswith("Request")
        for f in sorted(b.keys() - a.keys()):
            hint = "  -> new parameter: add it to the python and typescript signatures" if is_request else ""
            lines.append(f"{name}.{f}  added  ({describe(b[f])}){hint}")
        for f in sorted(a.keys() - b.keys()):
            lines.append(f"{name}.{f}  REMOVED  -> breaking for callers that read or send it")
        for f in sorted(a.keys() & b.keys()):
            if describe(a[f]) != describe(b[f]):
                lines.append(f"{name}.{f}  type {describe(a[f])} -> {describe(b[f])}")
            if f in rb and f not in ra:
                lines.append(f"{name}.{f}  now required")

    print("\n".join(lines) if lines else "No change to the public API.")


if __name__ == "__main__":
    main()
