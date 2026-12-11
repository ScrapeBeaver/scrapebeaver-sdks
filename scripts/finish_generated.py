"""Finish a generated client after OpenAPI Generator wrote it: our README and LICENSE, the
package's real name and metadata, and none of the generator's leftovers.

    python3 scripts/finish_generated.py <lang> <dir>      # called by scripts/generate.sh
"""

from __future__ import annotations

import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Files the generator writes for its own CI and repositories, not for a user of the package.
RELEASE_PROFILE = """        <profile>
            <id>release</id>
            <build>
                <plugins>
                    <plugin>
                        <groupId>org.apache.maven.plugins</groupId>
                        <artifactId>maven-gpg-plugin</artifactId>
                        <version>3.2.8</version>
                        <executions>
                            <execution>
                                <id>sign-artifacts</id>
                                <phase>verify</phase>
                                <goals><goal>sign</goal></goals>
                                <configuration>
                                    <gpgArguments><arg>--pinentry-mode</arg><arg>loopback</arg></gpgArguments>
                                </configuration>
                            </execution>
                        </executions>
                    </plugin>
                    <plugin>
                        <groupId>org.sonatype.central</groupId>
                        <artifactId>central-publishing-maven-plugin</artifactId>
                        <version>0.12.0</version>
                        <extensions>true</extensions>
                        <configuration>
                            <publishingServerId>central</publishingServerId>
                            <autoPublish>true</autoPublish>
                            <waitUntil>validated</waitUntil>
                        </configuration>
                    </plugin>
                </plugins>
            </build>
        </profile>"""
LEFTOVERS = [
    "git_push.sh", ".travis.yml", ".gitlab-ci.yml", "appveyor.yml", ".github",
    "build.gradle", "build.sbt", "settings.gradle", "gradle.properties", "gradle", "gradlew", "gradlew.bat",
]


def finish(lang: str, out: Path) -> None:
    for name in LEFTOVERS:
        path = out / name
        if path.is_dir():
            shutil.rmtree(path)
        elif path.exists():
            path.unlink()
    shutil.copy(ROOT / "LICENSE", out / "LICENSE")
    readme = ROOT / "generated" / "config" / f"{lang}.README.md"
    if readme.exists():
        shutil.copy(readme, out / "README.md")

    if lang == "ruby":
        spec = out / "scrapebeaver.gemspec"
        text = spec.read_text()
        text = re.sub(r"s\.files\s*=.*\n", 's.files         = Dir["lib/**/*.rb"] + %w[README.md LICENSE]\n', text)
        text = re.sub(r"s\.test_files\s*=.*\n", "", text)
        spec.write_text(text)
    elif lang == "csharp":
        # The generichost template writes an optional enum field without asking whether it was set
        # (OpenAPI Generator 7.17): a search without `safe` crashed in the client. Ask, as it does
        # for every other optional field.
        unset_enum = re.compile(
            r"( *)var (\w+)RawValue = (\w+)\.(\w+)EnumToJsonValue\((\w+)\.(\w+)Option\.Value!\.Value\);\n"
            r" *writer\.WriteString\(\"([^\"]+)\", \2RawValue\);\n"
        )
        # The key goes in X-API-Key as it is: the token's default "Bearer " prefix made it unknown.
        token = out / "src" / "ScrapeBeaver" / "Client" / "ApiKeyToken.cs"
        token.write_text(token.read_text().replace('string prefix = "Bearer "', 'string prefix = ""'))
        for model in (out / "src" / "ScrapeBeaver" / "Model").glob("*.cs"):
            text = model.read_text()
            fixed = unset_enum.sub(
                lambda m: (
                    f"{m[1]}if ({m[5]}.{m[6]}Option.IsSet && {m[5]}.{m[6]}Option.Value != null)\n"
                    f"{m[1]}{{\n"
                    f"{m[1]}    var {m[2]}RawValue = {m[3]}.{m[4]}EnumToJsonValue({m[5]}.{m[6]}Option.Value!.Value);\n"
                    f"{m[1]}    writer.WriteString(\"{m[7]}\", {m[2]}RawValue);\n"
                    f"{m[1]}}}\n\n"
                ),
                text,
            )
            if fixed != text:
                model.write_text(fixed)
    elif lang == "php":
        path = out / "composer.json"
        composer = json.loads(path.read_text())
        composer["name"] = "scrapebeaver/scrapebeaver"
        composer.pop("version", None)  # Packagist takes the version from the tag
        composer["homepage"] = "https://scrapebeaver.com/docs/sdks/php"
        composer["keywords"] = ["scrapebeaver", "serp", "google", "search", "llm", "chatgpt", "gemini", "api", "sdk"]
        path.write_text(json.dumps(composer, indent=4, ensure_ascii=False) + "\n")
        # Packagist reads composer.json at the root of a repository, and versions from its tags:
        # the package is published from this repository's root, pointing at generated/php, and its
        # releases are tags vX.Y.Z (the other SDKs' tags have a prefix).
        root = {key: composer[key] for key in ("name", "description", "keywords", "homepage", "license", "authors", "require")}
        root["type"] = "library"
        root["autoload"] = {"psr-4": {"ScrapeBeaver\\": "generated/php/lib/"}}
        root["support"] = {"issues": "https://github.com/ScrapeBeaver/scrapebeaver-sdks/issues", "docs": "https://scrapebeaver.com/docs/sdks/php"}
        (ROOT / "composer.json").write_text(json.dumps(root, indent=4, ensure_ascii=False) + "\n")
    elif lang == "java":
        # Maven Central: `mvn -P release deploy` signs every jar and uploads them to the Central Portal.
        pom = out / "pom.xml"
        text = pom.read_text()
        start = text.index("        <profile>\n            <id>sign-artifacts</id>")
        end = text.index("        </profile>", start) + len("        </profile>")
        text = text[:start] + RELEASE_PROFILE + text[end:]
        pom.write_text(text)


if __name__ == "__main__":
    finish(sys.argv[1], Path(sys.argv[2]))
