"""Where does a site rank on Google for each keyword? A small rank tracker on the ScrapeBeaver SDK.

    pip install scrapebeaver
    export SCRAPEBEAVER_API_KEY=your_api_key
    python rank.py scrapebeaver.com "serp api" "google search api" --country US
"""

from __future__ import annotations

import argparse
import asyncio
from urllib.parse import urlparse

from scrapebeaver import AsyncScrapeBeaver, ScrapeBeaverError


def host(link: str) -> str:
    return urlparse(link).netloc.lower().removeprefix("www.")


async def rank(client: AsyncScrapeBeaver, domain: str, keyword: str, country: str, pages: int) -> str:
    try:
        answer = await client.search(keyword, country=country, pages=pages)
    except ScrapeBeaverError as e:
        return f"{keyword!r}: error {e}"
    if not answer.organic_success:
        return f"{keyword!r}: Google gave no results ({answer.search_metadata.verdict})"
    results = [r for page in (answer.pages or [answer]) for r in page.organic_results]
    for place, r in enumerate(results, start=1):
        if host(r.link) == domain or host(r.link).endswith("." + domain):
            return f"{keyword!r}: #{place} {r.link}"
    return f"{keyword!r}: not in the top {len(results)}"


async def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("domain")
    parser.add_argument("keywords", nargs="+")
    parser.add_argument("--country", default="US")
    parser.add_argument("--pages", type=int, default=1, help="pages of results to look through (each is a search)")
    args = parser.parse_args()

    domain = args.domain.lower().removeprefix("www.")
    async with AsyncScrapeBeaver() as client:
        lines = await asyncio.gather(*(rank(client, domain, k, args.country, args.pages) for k in args.keywords))
        usage = await client.usage(since="1h")
    print("\n".join(lines))
    print(f"\nsearches in the last hour: {usage.searches}, credits: {usage.credits}")


if __name__ == "__main__":
    asyncio.run(main())
