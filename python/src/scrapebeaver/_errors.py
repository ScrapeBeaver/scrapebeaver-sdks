from __future__ import annotations

from typing import Any


class ScrapeBeaverError(Exception):
    """Every error the SDK raises. `status` is None when no HTTP answer came."""

    def __init__(
        self,
        message: str,
        *,
        status: int | None = None,
        body: Any = None,
        request_id: str | None = None,
    ) -> None:
        super().__init__(message)
        self.message = message
        self.status = status
        self.body = body
        self.request_id = request_id

    @property
    def detail(self) -> str | None:
        if isinstance(self.body, dict) and isinstance(self.body.get("detail"), str):
            return self.body["detail"]
        return None


class APIConnectionError(ScrapeBeaverError):
    """The API could not be reached, or the connection broke before an answer."""


class APITimeoutError(APIConnectionError):
    """No answer within the timeout."""


class AuthenticationError(ScrapeBeaverError):
    """401 or 403: the key is missing, wrong or revoked."""


class InsufficientCreditsError(ScrapeBeaverError):
    """402: the account's credits are used. Waiting does not help; buying credits does."""

    @property
    def balance(self) -> int | None:
        return self.body.get("balance") if isinstance(self.body, dict) else None


class RateLimitError(ScrapeBeaverError):
    """429: one of the account's limits. `limit` is `concurrency`, `rate` or `monthly`."""

    @property
    def limit(self) -> str | None:
        return self.body.get("limit") if isinstance(self.body, dict) else None

    @property
    def allowed(self) -> int | None:
        return self.body.get("allowed") if isinstance(self.body, dict) else None

    @property
    def retry_after(self) -> int | None:
        return self.body.get("retry_after") if isinstance(self.body, dict) else None


class ConflictError(ScrapeBeaverError):
    """409: the `request_id` was used for another request, or its first request is still running."""


class InvalidRequestError(ScrapeBeaverError):
    """400, 404 or 422: the request itself is wrong. `errors` lists what, for a 422."""

    @property
    def errors(self) -> list[Any]:
        detail = self.body.get("detail") if isinstance(self.body, dict) else None
        return detail if isinstance(detail, list) else []


class SearchFailedError(ScrapeBeaverError):
    """502: Google was asked and the page did not come. Not billed.

    `response` is the typed answer; its `search_metadata.verdict` says what came instead.
    """

    def __init__(self, message: str, *, response: Any = None, **kwargs: Any) -> None:
        super().__init__(message, **kwargs)
        self.response = response

    @property
    def verdict(self) -> str | None:
        meta = self.body.get("search_metadata") if isinstance(self.body, dict) else None
        return meta.get("verdict") if isinstance(meta, dict) else None


class ServiceUnavailableError(ScrapeBeaverError):
    """503: no capacity. With `retry_after`, nothing was started and the same request can be sent again."""

    def __init__(self, message: str, *, retry_after: float | None = None, **kwargs: Any) -> None:
        super().__init__(message, **kwargs)
        self.retry_after = retry_after
