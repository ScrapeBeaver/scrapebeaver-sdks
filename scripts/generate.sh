#!/usr/bin/env bash
# Regenerate every file derived from openapi/openapi.json. Run after scripts/export-openapi.sh.
#   scripts/generate.sh            # all
#   scripts/generate.sh python     # one target
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
spec="$root/openapi/openapi.json"
targets=${*:-python typescript go generated}

for target in $targets; do
  case "$target" in
    python)
      uvx --from 'datamodel-code-generator==0.109.0' datamodel-codegen \
        --input "$spec" --input-file-type openapi \
        --output "$root/python/src/scrapebeaver/models.py" \
        --output-model-type pydantic_v2.BaseModel --target-python-version 3.10 \
        --extra-fields allow --enum-field-as-literal all --field-constraints \
        --use-field-description --use-schema-description --use-standard-collections \
        --use-union-operator --use-default-kwarg --collapse-root-models --disable-timestamp \
        --formatters black isort \
        --custom-file-header '# Generated from openapi/openapi.json by scripts/generate.sh. Do not edit by hand.'
      ;;
    typescript)
      (cd "$root/typescript" && npx openapi-typescript ../openapi/openapi.json -o src/schema.ts --root-types --root-types-no-schema-prefix)
      ;;
    go)
      python3 "$root/scripts/gen_go.py" "$spec" "$root/go/types.go"
      ;;
    generated)
      # Java, C#, PHP, Ruby with OpenAPI Generator (Docker), from generated/openapi.json: the spec
      # made safe for generators (scripts/generated_spec.py says how), then finished by
      # scripts/finish_generated.py (our README, LICENSE, package name, no leftovers).
      python3 "$root/scripts/generated_spec.py" "$spec" "$root/generated/openapi.json"
      for config in "$root"/generated/config/*.yaml; do
        lang=$(basename "$config" .yaml)
        rm -rf "$root/generated/$lang"
        docker run --rm -u "$(id -u):$(id -g)" -v "$root:/local" openapitools/openapi-generator-cli:v7.17.0 generate \
          -i /local/generated/openapi.json -c "/local/generated/config/$lang.yaml" -o "/local/generated/$lang" \
          --git-user-id ScrapeBeaver --git-repo-id scrapebeaver-sdks >/dev/null
        python3 "$root/scripts/finish_generated.py" "$lang" "$root/generated/$lang"
      done
      ;;
    *) echo "unknown target: $target" >&2; exit 2 ;;
  esac
  echo "generated: $target"
done
