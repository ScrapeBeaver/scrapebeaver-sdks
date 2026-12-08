"""Go structs for every schema of openapi/openapi.json, with no dependency beyond the standard library.

Rules: an object becomes a struct; a nested object a pointer (nil when the API left it out);
`X | null` becomes X; a list a slice; a map `map[string]T`; a date-time a string (RFC 3339, left to
the caller to parse); a union of different types `any`.

    python scripts/gen_go.py openapi/openapi.json go/types.go
"""

from __future__ import annotations

import json
import re
import subprocess
import sys
import textwrap
from typing import Any

INITIALISMS = {"id", "url", "html", "ai", "api", "ms", "uule", "gl", "hl", "json", "csv", "http", "ip"}


def go_name(name: str) -> str:
    parts = re.split(r"[_\-\s]+", name)
    out = []
    for p in parts:
        if not p:
            continue
        out.append(p.upper() if p.lower() in INITIALISMS else p[:1].upper() + p[1:])
    result = "".join(out)
    return result if result[:1].isalpha() else "X" + result


def type_name(schema_name: str) -> str:
    """The schema's own name, with Go initialisms: AiOverviewRequest -> AIOverviewRequest."""
    return re.sub(r"Ai(?=[A-Z])", "AI", schema_name).replace("Html", "HTML")


def non_null(schema: dict[str, Any]) -> list[dict[str, Any]]:
    options = schema.get("anyOf") or schema.get("oneOf")
    if options:
        return [o for o in options if o.get("type") != "null"]
    return [schema]


def go_type(schema: dict[str, Any], *, pointer_objects: bool = True) -> str:
    options = non_null(schema)
    if len(options) != 1:
        return "any"
    s = options[0]
    if "$ref" in s:
        name = type_name(s["$ref"].rsplit("/", 1)[1])
        return ("*" if pointer_objects else "") + name
    t = s.get("type")
    if t == "string":
        return "string"
    if t == "integer":
        return "int"
    if t == "number":
        return "float64"
    if t == "boolean":
        return "bool"
    if t == "array":
        return "[]" + go_type(s.get("items", {}), pointer_objects=False)
    if t == "object" or "additionalProperties" in s:
        extra = s.get("additionalProperties")
        if isinstance(extra, dict) and extra:
            return "map[string]" + go_type(extra, pointer_objects=False)
        return "map[string]any"
    if "const" in s:
        return "string"
    return "any"


def comment(text: str | None, indent: str) -> str:
    if not text:
        return ""
    lines = []
    for para in text.strip().splitlines():
        lines += textwrap.wrap(para, 100) or [""]
    return "".join(f"{indent}// {line}\n" for line in lines)


def struct(name: str, schema: dict[str, Any]) -> str:
    out = comment(schema.get("description") or schema.get("title"), "")
    props = schema.get("properties", {})
    if not props:
        return out + f"type {type_name(name)} map[string]any\n"
    out += f"type {type_name(name)} struct {{\n"
    for prop, ps in props.items():
        desc = ps.get("description")
        out += comment(desc, "\t")
        out += f'\t{go_name(prop)} {go_type(ps)} `json:"{prop},omitempty"`\n'
    out += "}\n"
    return out


def main() -> None:
    source, target = sys.argv[1], sys.argv[2]
    spec = json.load(open(source, encoding="utf-8"))
    schemas = spec["components"]["schemas"]
    parts = [
        "// Code generated from openapi/openapi.json by scripts/gen_go.py. DO NOT EDIT.\n\n"
        "package scrapebeaver\n"
    ]
    for name in sorted(schemas):
        parts.append(struct(name, schemas[name]))
    with open(target, "w", encoding="utf-8") as f:
        f.write("\n".join(parts))
    subprocess.run(["gofmt", "-w", target], check=True)
    print(f"{target}: {len(schemas)} types")


if __name__ == "__main__":
    main()
