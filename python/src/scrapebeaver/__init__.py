"""The official Python SDK for the ScrapeBeaver API: Google Search, News, Images, Videos and AI Overview as JSON.

    from scrapebeaver import ScrapeBeaver

    client = ScrapeBeaver()  # reads SCRAPEBEAVER_API_KEY
    page = client.search("coffee shops london", country="GB")
    for result in page.organic_results:
        print(result.position, result.title, result.link)
"""

from . import models
from ._client import AsyncScrapeBeaver, ScrapeBeaver
from ._core import HtmlPage
from ._errors import (
    APIConnectionError,
    APITimeoutError,
    AuthenticationError,
    ConflictError,
    InsufficientCreditsError,
    InvalidRequestError,
    RateLimitError,
    ScrapeBeaverError,
    SearchFailedError,
    ServiceUnavailableError,
)
from ._version import __version__

__all__ = [
    "APIConnectionError",
    "APITimeoutError",
    "AsyncScrapeBeaver",
    "AuthenticationError",
    "ConflictError",
    "HtmlPage",
    "InsufficientCreditsError",
    "InvalidRequestError",
    "RateLimitError",
    "ScrapeBeaver",
    "ScrapeBeaverError",
    "SearchFailedError",
    "ServiceUnavailableError",
    "__version__",
    "models",
]
