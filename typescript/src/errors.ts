/** Every error the SDK throws. `status` is undefined when no HTTP answer came. */
export class ScrapeBeaverError extends Error {
  readonly status: number | undefined;
  readonly body: unknown;
  readonly requestId: string | undefined;

  constructor(message: string, options: { status?: number; body?: unknown; requestId?: string; cause?: unknown } = {}) {
    super(message, options.cause === undefined ? undefined : { cause: options.cause });
    this.name = new.target.name;
    this.status = options.status;
    this.body = options.body;
    this.requestId = options.requestId;
  }

  /** What the API said went wrong. */
  get detail(): string | undefined {
    const detail = field(this.body, 'detail') ?? field(field(this.body, 'error'), 'message');
    return typeof detail === 'string' ? detail : undefined;
  }

  /** The error's code where the API gives one (the LLM API: `insufficient_credits`, `rate_limited` …). */
  get code(): string | undefined {
    const code = field(field(this.body, 'error'), 'code');
    return typeof code === 'string' ? code : undefined;
  }
}

/** The API could not be reached, or the connection broke before an answer. */
export class APIConnectionError extends ScrapeBeaverError {}

/** No answer within the timeout. */
export class APITimeoutError extends APIConnectionError {}

/** 401 or 403: the key is missing, wrong or revoked. */
export class AuthenticationError extends ScrapeBeaverError {}

/** 402: the account's credits are used. Waiting does not help; buying credits does. */
export class InsufficientCreditsError extends ScrapeBeaverError {
  get balance(): number | undefined {
    return field(this.body, 'balance') as number | undefined;
  }
}

/** 429: one of the account's limits. `limit` is `concurrency`, `rate` or `monthly`. */
export class RateLimitError extends ScrapeBeaverError {
  readonly #retryAfterHeader: number | undefined;

  constructor(message: string, options: { status?: number; body?: unknown; requestId?: string; retryAfter?: number }) {
    super(message, options);
    this.#retryAfterHeader = options.retryAfter;
  }
  get limit(): 'concurrency' | 'rate' | 'monthly' | undefined {
    const limit = field(this.body, 'limit');
    if (typeof limit === 'string') return limit as 'concurrency' | 'rate' | 'monthly';
    return ({ rate_limited: 'rate', concurrency_limited: 'concurrency' } as const)[
      this.code as 'rate_limited' | 'concurrency_limited'
    ];
  }
  get allowed(): number | undefined {
    return field(this.body, 'allowed') as number | undefined;
  }
  /** Seconds until the same request can be sent again. */
  get retryAfter(): number | undefined {
    return (field(this.body, 'retry_after') as number | undefined) ?? this.#retryAfterHeader;
  }
}

/**
 * 409: the `request_id` or `Idempotency-Key` was used for another request, its first request is
 * still running, or an LLM task that has finished was asked to cancel.
 */
export class ConflictError extends ScrapeBeaverError {}

/** 400, 404 or 422: the request itself is wrong. `errors` lists what, for a 422. */
export class InvalidRequestError extends ScrapeBeaverError {
  get errors(): unknown[] {
    const detail = field(this.body, 'detail');
    if (Array.isArray(detail)) return detail;
    const details = field(field(this.body, 'error'), 'details');
    return Array.isArray(details) ? details : [];
  }
}

/** 502: Google was asked and the page did not come. Not billed. `response` is the typed answer. */
export class SearchFailedError<T = unknown> extends ScrapeBeaverError {
  get response(): T | undefined {
    return this.body as T | undefined;
  }
  get verdict(): string | undefined {
    return field(field(this.body, 'search_metadata'), 'verdict') as string | undefined;
  }
}

/** 503: no capacity. With `retryAfter`, nothing was started and the same request can be sent again. */
export class ServiceUnavailableError extends ScrapeBeaverError {
  readonly retryAfter: number | undefined;

  constructor(message: string, options: { status?: number; body?: unknown; requestId?: string; retryAfter?: number }) {
    super(message, options);
    this.retryAfter = options.retryAfter;
  }
}

function field(value: unknown, key: string): unknown {
  return value !== null && typeof value === 'object' ? (value as Record<string, unknown>)[key] : undefined;
}
