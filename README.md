# ScrapeBeaver SDKs

Client libraries for the [ScrapeBeaver API](https://scrapebeaver.com): Google Search, News,
Images, Videos and AI Overview results as JSON.

| Language | Folder | Install | Kind |
|---|---|---|---|
| Python 3.10+ | [`python/`](python) | `pip install scrapebeaver` | hand-written, sync + async |
| TypeScript / JavaScript | [`typescript/`](typescript) | `npm install scrapebeaver` | hand-written, no dependencies |
| Go 1.23+ | [`go/`](go) | `go get github.com/scrapebeaver/scrapebeaver-sdks/go` | hand-written, standard library only |
| Java 11+ | [`generated/java/`](generated/java) | not published yet | generated |
| C# / .NET 8 | [`generated/csharp/`](generated/csharp) | not published yet | generated |
| PHP | [`generated/php/`](generated/php) | not published yet | generated |
| Ruby | [`generated/ruby/`](generated/ruby) | not published yet | generated |

The hand-written SDKs share one design ([docs/DESIGN.md](docs/DESIGN.md)): the same methods,
`SCRAPEBEAVER_API_KEY` from the environment, a `request_id` on every search so retries are never
billed twice, the same retry rules and the same error kinds.

## How the repository works

```
openapi/openapi.json      the API's OpenAPI document, the source of every type
scripts/generate.sh       regenerate the Python models, TypeScript types, Go structs and generated/
scripts/spec_diff.py      what changed in the API between two versions of the document
generated/config/*.yaml   OpenAPI Generator settings for the generated clients
docs/DESIGN.md            what every hand-written SDK does the same way
```

Files marked as generated are never edited by hand: change the spec and run
`scripts/generate.sh`. Each SDK's tests: `uv run pytest` in `python/`, `npm test` in
`typescript/`, `go test ./...` in `go/`.

Releases are tags (`python-vX.Y.Z`, `typescript-vX.Y.Z`, `go/vX.Y.Z`): the Release workflow
publishes each to PyPI, npm or the Go module proxy, with provenance. Questions and bugs: open
an issue, or write to dev@scrapebeaver.com.
