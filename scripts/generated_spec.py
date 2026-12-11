"""The spec the generated clients (Java, C#, PHP, Ruby) are built from: openapi/openapi.json, made
safe for code generators. Python, TypeScript and Go keep reading openapi/openapi.json as it is.

    python3 scripts/generated_spec.py openapi/openapi.json generated/openapi.json

What changes, and why:
- Answers have no closed lists. An `enum` or `const` in a schema the API answers with becomes a
  plain string, its values kept in the description: generated clients reject a value they do not
  know, so a new ledger kind or task status on the server would break every installed client.
- An optional request field is just optional, not "optional or null". Generators write such a
  field even when it was never set (C#'s search crashed on `safe`, `time_range`, `device`).
- One way to send the key: `X-API-Key`. With the bearer scheme beside it, clients send both
  headers or (C#) refuse to start without a second token.
- Every operation can answer `401`, so clients have a typed answer for a wrong key.
- Creating an LLM task answers `200` when the task is already done (finished within `wait_seconds`,
  or an `Idempotency-Key` repeat) and `202` otherwise; the LLM API's spec lists only `202`, so a
  client read a finished task as no answer. Both are listed.
- `info.description` says what the API is, where generators put it in READMEs and package metadata.
"""

from __future__ import annotations

import copy
import json
import sys
from typing import Any

DESCRIPTION = (
    "ScrapeBeaver API: Google Search, News, Images, Videos and AI Overview results as JSON, "
    "answers of ChatGPT, Gemini and Meta AI with their sources, and the account's credits. "
    "Send your API key in the X-API-Key header. Docs: https://scrapebeaver.com/docs"
)
UNAUTHORIZED = {"description": "Missing, unknown or revoked API key, or a suspended account."}


def refs(node: Any) -> set[str]:
    """Names of the schemas a node refers to, directly."""
    found: set[str] = set()
    if isinstance(node, dict):
        ref = node.get("$ref")
        if isinstance(ref, str) and ref.startswith("#/components/schemas/"):
            found.add(ref.rsplit("/", 1)[1])
        for value in node.values():
            found |= refs(value)
    elif isinstance(node, list):
        for value in node:
            found |= refs(value)
    return found


def reachable(start: set[str], schemas: dict[str, Any]) -> set[str]:
    seen: set[str] = set()
    todo = list(start)
    while todo:
        name = todo.pop()
        if name in seen or name not in schemas:
            continue
        seen.add(name)
        todo.extend(refs(schemas[name]))
    return seen


def open_lists(node: Any) -> None:
    """Drop `enum` and `const` below a node, keeping the values in the description."""
    if isinstance(node, dict):
        values = node.pop("enum", None)
        if "const" in node:
            values = [node.pop("const")]
        if values is not None:
            node.setdefault("type", "string")
            listed = ", ".join(f"`{value}`" for value in values if value is not None)
            note = f"Known values: {listed}; new ones may be added."
            node["description"] = f"{node['description']} {note}" if node.get("description") else note
        for value in node.values():
            open_lists(value)
    elif isinstance(node, list):
        for value in node:
            open_lists(value)


def not_null(prop: dict[str, Any]) -> dict[str, Any]:
    """`anyOf: [X, {type: null}]` as X, with the outer description and title."""
    choices = prop.get("anyOf")
    if not isinstance(choices, list):
        return prop
    kept = [choice for choice in choices if choice != {"type": "null"}]
    if len(kept) != 1 or len(kept) == len(choices):
        return prop
    single = dict(kept[0])
    for key in ("title", "description", "examples"):
        if key in prop and key not in single:
            single[key] = prop[key]
    if prop.get("default") is not None:
        single["default"] = prop["default"]
    return single


def main(source: str, target: str) -> None:
    spec = copy.deepcopy(json.load(open(source)))
    schemas = spec["components"]["schemas"]

    answered, asked = set(), set()
    for item in spec["paths"].values():
        for operation in item.values():
            answered |= refs(operation.get("responses", {}))
            asked |= refs(operation.get("requestBody", {})) | refs(operation.get("parameters", []))
    answered = reachable(answered, schemas)
    asked = reachable(asked, schemas) - answered

    for name in answered:
        open_lists(schemas[name])
    for name in asked:
        schema = schemas[name]
        required = set(schema.get("required", []))
        for prop_name, prop in schema.get("properties", {}).items():
            if prop_name not in required:
                schema["properties"][prop_name] = not_null(prop)

    for item in spec["paths"].values():
        for operation in item.values():
            operation["security"] = [{"ApiKey": []}]
            responses = operation.setdefault("responses", {})
            responses.setdefault("401", UNAUTHORIZED)
            if operation.get("operationId") == "createLlmTask" and "202" in responses:
                responses.setdefault("200", {**responses["202"], "description": "The task is already done."})
            for parameter in operation.get("parameters", []):
                if not parameter.get("required") and "schema" in parameter:
                    parameter["schema"] = not_null(parameter["schema"])
    spec["components"]["securitySchemes"] = {
        name: scheme for name, scheme in spec["components"]["securitySchemes"].items() if name == "ApiKey"
    }
    spec["info"]["description"] = DESCRIPTION

    with open(target, "w") as out:
        json.dump(spec, out, indent=2, ensure_ascii=False)
        out.write("\n")
    print(f"{target}: {len(answered)} answer schemas opened, {len(asked)} request schemas made non-null")


if __name__ == "__main__":
    main(*sys.argv[1:3])
