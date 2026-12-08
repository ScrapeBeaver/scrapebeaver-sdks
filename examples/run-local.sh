#!/usr/bin/env bash
# Build each SDK from this repository, install the build into its example app as a user would,
# and run the app against the live API. Needs SCRAPEBEAVER_API_KEY (or a .env at the repo root);
# spends about 6 credits.
set -euo pipefail
root=$(cd "$(dirname "$0")/.." && pwd)
[ -f "$root/.env" ] && set -a && . "$root/.env" && set +a
: "${SCRAPEBEAVER_API_KEY:?set SCRAPEBEAVER_API_KEY or put it in $root/.env}"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
cp -r "$root/examples/." "$work/"

echo "== Python: rank tracker"
(cd "$root/python" && uv build -q -o "$work/dist")
(cd "$work/python-rank-tracker" && uv venv -q .venv && uv pip install -q --python .venv/bin/python "$work"/dist/*.whl \
  && .venv/bin/python rank.py scrapebeaver.com "serp api" "google search api")

echo; echo "== TypeScript: news digest"
(cd "$root/typescript" && npm run -s build && npm pack -s --pack-destination "$work" >/dev/null)
(cd "$work/typescript-news-digest" && npm install -s "$work"/scrapebeaver-*.tgz && node digest.ts "electric cars" "solar power")

echo; echo "== Go: SERP monitor"
(cd "$work/go-serp-monitor" && go mod edit -replace "github.com/scrapebeaver/scrapebeaver-sdks/go=$root/go" \
  && go mod tidy && go run . "best crm" "project management software")
