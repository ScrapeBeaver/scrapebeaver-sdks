"""Set an SDK's version everywhere it is written, and print the tag that releases it.

    python3 scripts/bump.py python 0.2.0
    python3 scripts/bump.py typescript minor      # major | minor | patch | X.Y.Z
    python3 scripts/bump.py go patch
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

FILES = {
    "python": [("python/src/scrapebeaver/_version.py", r'__version__ = "([^"]+)"', '__version__ = "{v}"')],
    "typescript": [
        ("typescript/src/version.ts", r"VERSION = '([^']+)'", "VERSION = '{v}'"),
        ("typescript/package.json", r'"version": "([^"]+)"', '"version": "{v}"'),
    ],
    "go": [("go/client.go", r'const Version = "([^"]+)"', 'const Version = "{v}"')],
}
# The generated clients: their version is in the generator's settings (then run
# scripts/generate.sh generated). PHP's tags have no prefix: Packagist reads vX.Y.Z only.
GENERATED = {"java": "artifactVersion", "csharp": "packageVersion", "php": "artifactVersion", "ruby": "gemVersion"}
for _lang, _key in GENERATED.items():
    FILES[_lang] = [
        (f"generated/config/{_lang}.yaml", rf"{_key}: (\S+)", f"{_key}: {{v}}"),
        (f"generated/config/{_lang}.yaml", rf"httpUserAgent: scrapebeaver-{_lang}/(\S+)", f"httpUserAgent: scrapebeaver-{_lang}/{{v}}"),
    ]
TAG = {"python": "python-v{v}", "typescript": "typescript-v{v}", "go": "go/v{v}",
       "java": "java-v{v}", "csharp": "csharp-v{v}", "php": "v{v}", "ruby": "ruby-v{v}"}


def current(sdk: str) -> str:
    path, pattern, _ = FILES[sdk][0]
    match = re.search(pattern, (ROOT / path).read_text())
    assert match, f"no version in {path}"
    return match.group(1)


def next_version(now: str, step: str) -> str:
    if re.fullmatch(r"\d+\.\d+\.\d+", step):
        return step
    major, minor, patch = map(int, now.split("."))
    if step == "major":
        return f"{major + 1}.0.0"
    if step == "minor":
        return f"{major}.{minor + 1}.0"
    if step == "patch":
        return f"{major}.{minor}.{patch + 1}"
    raise SystemExit(f"not a version or step: {step}")


def main() -> None:
    sdk, step = sys.argv[1], sys.argv[2]
    if sdk not in FILES:
        raise SystemExit(f"sdk is one of {', '.join(FILES)}")
    now = current(sdk)
    version = next_version(now, step)
    for path, pattern, replacement in FILES[sdk]:
        file = ROOT / path
        text = file.read_text()
        updated, n = re.subn(pattern, replacement.format(v=version), text, count=1)
        assert n == 1, f"version not found in {path}"
        file.write_text(updated)
    if sdk == "typescript":
        lock = ROOT / "typescript/package-lock.json"
        data = json.loads(lock.read_text())
        data["version"] = version
        data["packages"][""]["version"] = version
        lock.write_text(json.dumps(data, indent=2) + "\n")
    print(f"{sdk}: {now} -> {version}")
    if sdk in GENERATED:
        print("then: scripts/generate.sh generated")
    print(f"release tag, after the PR is merged: {TAG[sdk].format(v=version)}")


if __name__ == "__main__":
    main()
