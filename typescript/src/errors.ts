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

  /** The API's `detail` message, when it sent one. */
  get detail(): string | undefined {
    const detail = field(this.body, 'detail');
    return typeof detail === 'string' ? detail : undefined;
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
  get limit(): 'concurrency' | 'rate' | 'monthly' | undefined {
    return field(this.body, 'limit') as 'concurrency' | 'rate' | 'monthly' | undefined;
  }
  get allowed(): number | undefined {
    return field(this.body, 'allowed') as number | undefined;
  }
  get retryAfter(): number | undefined {
    return field(this.body, 'retry_after') as number | undefined;
  }
}

/** 409: the `request_id` was used for another request, or its first request is still running. */
export class ConflictError extends ScrapeBeaverError {}

/** 400, 404 or 422: the request itself is wrong. `errors` lists what, for a 422. */
export class InvalidRequestError extends ScrapeBeaverError {
  get errors(): unknown[] {
    const detail = field(this.body, 'detail');
    return Array.isArray(detail) ? detail : [];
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
