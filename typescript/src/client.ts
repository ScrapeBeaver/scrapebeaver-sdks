import {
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
} from './errors.js';
import type {
  AiOverviewRequest,
  AiOverviewSearchResponse,
  ClientLimitsResponse,
  ExportResponse,
  ImagesSearchRequest,
  ImagesSearchResponse,
  LightSearchRequest,
  LightSearchResponse,
  NewsSearchRequest,
  NewsSearchResponse,
  ResolveResponse,
  Search,
  UsageResponse,
  VideosSearchRequest,
  VideosSearchResponse,
} from './schema.js';
import { VERSION } from './version.js';

export const DEFAULT_BASE_URL = 'https://api.scrapebeaver.com';
const DEFAULT_TIMEOUT_MS = 90_000;
const RESOLVE_WAIT_TIMEOUT_MS = 200_000;
const BACKOFF_BASE_MS = 500;
const BACKOFF_MAX_MS = 8_000;
const UNAVAILABLE_WAIT_MAX_MS = 30_000;
const LIMIT_WAIT_MAX_MS = 60_000;

export interface ClientOptions {
  /** Default: `SCRAPEBEAVER_API_KEY` from the environment. */
  apiKey?: string;
  /** Default: `https://api.scrapebeaver.com`, or `SCRAPEBEAVER_BASE_URL`. */
  baseURL?: string;
  /** Per attempt, in milliseconds. Default 90 000. */
  timeout?: number;
  /** Default 2; 0 turns retries off. */
  maxRetries?: number;
  /** Your own `fetch` (a proxy agent, a test double). Default: the global `fetch`. */
  fetch?: typeof fetch;
}

/** What every call takes besides its parameters. */
export interface RequestOptions {
  /** Overrides the client's timeout for this call, in milliseconds. */
  timeout?: number;
  /** Cancels the call. */
  signal?: AbortSignal;
  /** Parameters this SDK version does not know yet, sent as they are. */
  extraBody?: Record<string, unknown>;
}

type JsonFormat = { format?: 'json' | 'both' };
export type SearchParams = Partial<Omit<LightSearchRequest, 'format'>> & JsonFormat & RequestOptions;
export type SearchHtmlParams = Partial<Omit<LightSearchRequest, 'format' | 'pages' | 'ai_overview'>> & RequestOptions;
export type NewsParams = Partial<Omit<NewsSearchRequest, 'format' | 'query'>> & JsonFormat & RequestOptions;
export type ImagesParams = Partial<Omit<ImagesSearchRequest, 'format' | 'query'>> & JsonFormat & RequestOptions;
export type VideosParams = Partial<Omit<VideosSearchRequest, 'format' | 'query'>> & JsonFormat & RequestOptions;
export type TabHtmlParams = Omit<NewsParams, 'format'>;
export type AiOverviewParams = Partial<Omit<AiOverviewRequest, 'query'>> & RequestOptions;
export interface ResolveParams extends Omit<RequestOptions, 'extraBody'> {
  /** At most 50 of the search's `/goto` links. Default: all of them. */
  links?: string[];
  /** Hold the call until Google lets the links through (about 150 s after the search). */
  wait?: boolean;
}
export interface PeriodParams {
  /** How far back from now, within the last 24 hours: `90m`, `6h`, `24h`. Default `24h`. */
  since?: string;
  /** Start of the period (UTC). Instead of `since`. */
  from?: string | Date;
  /** End of the period (UTC), not included. Needs `from`. */
  to?: string | Date;
  signal?: AbortSignal;
}
export interface ExportParams extends PeriodParams {
  cursor?: string;
  /** Searches per page, 1 to 1000. Default 200. */
  limit?: number;
  order?: 'asc' | 'desc';
}

/** Google's page itself, from the `*Html` methods. */
export interface HtmlPage {
  html: string;
  searchId: string | null;
  verdict: string | null;
}

interface Call {
  method: 'GET' | 'POST';
  path: string;
  body?: Record<string, unknown>;
  query?: Record<string, string | number | undefined>;
  html?: boolean;
  timeout?: number;
  signal?: AbortSignal;
}

/**
 * The ScrapeBeaver API.
 *
 * ```ts
 * const client = new ScrapeBeaver(); // reads SCRAPEBEAVER_API_KEY
 * const page = await client.search('coffee shops london', { country: 'GB' });
 * ```
 */
export class ScrapeBeaver {
  readonly baseURL: string;
  readonly timeout: number;
  readonly maxRetries: number;
  readonly #apiKey: string;
  readonly #fetch: typeof fetch;

  constructor(options: ClientOptions = {}) {
    const apiKey = options.apiKey ?? env('SCRAPEBEAVER_API_KEY') ?? env('SCRAPEBEAVER_KEY');
    if (!apiKey) {
      throw new AuthenticationError(
        'No API key. Pass { apiKey } or set SCRAPEBEAVER_API_KEY. Create a key at https://scrapebeaver.com/account',
      );
    }
    this.#apiKey = apiKey;
    this.baseURL = (options.baseURL ?? env('SCRAPEBEAVER_BASE_URL') ?? DEFAULT_BASE_URL).replace(/\/+$/, '');
    this.timeout = options.timeout ?? DEFAULT_TIMEOUT_MS;
    this.maxRetries = options.maxRetries ?? 2;
    const f = options.fetch ?? globalThis.fetch;
    if (!f) throw new ScrapeBeaverError('No fetch in this runtime: pass { fetch } (Node 18+ has it built in).');
    this.#fetch = f;
  }

  // Google Search

  /**
   * Google's results for a query (or your own Google results `url`). Billed when it answers.
   * Check `organic_success` first; page 2 is `{ start: page.pagination.next_start }`.
   */
  search(query: string, params?: SearchParams): Promise<LightSearchResponse>;
  search(params: SearchParams & ({ query: string } | { url: string })): Promise<LightSearchResponse>;
  search(queryOrParams: string | SearchParams, params: SearchParams = {}): Promise<LightSearchResponse> {
    const p = typeof queryOrParams === 'string' ? { ...params, query: queryOrParams } : queryOrParams;
    return this.#run(searchCall('/v1/search/light', queryOrUrl(p), p));
  }

  /** Google's results page itself, as HTML. */
  searchHtml(query: string, params?: SearchHtmlParams): Promise<HtmlPage> {
    const p = { ...params, query };
    return this.#run(searchCall('/v1/search/light', queryOrUrl(p), p, true));
  }

  /** Google's AI Overview for a query, with the pages it cites. `ai_overview` is absent when Google gave none. */
  aiOverview(query: string, params: AiOverviewParams = {}): Promise<AiOverviewSearchResponse> {
    return this.#run(searchCall('/v1/search/ai-overview', { query }, params));
  }

  /**
   * The site addresses behind a search's pending `/goto` links. Free. Pass the search or its id;
   * `{ wait: true }` holds the call until Google lets the links through.
   */
  resolve(search: string | { search_metadata: { id: string } }, params: ResolveParams = {}): Promise<ResolveResponse> {
    const id = typeof search === 'string' ? search : search?.search_metadata?.id;
    if (!id) throw new TypeError('pass a search or its search_metadata.id');
    return this.#run({
      method: 'POST',
      path: '/v1/resolve',
      body: compact({ id, links: params.links, wait: params.wait ?? false }),
      timeout: params.timeout ?? (params.wait ? RESOLVE_WAIT_TIMEOUT_MS : undefined),
      signal: params.signal,
    });
  }

  // Google News, Images, Videos

  /** Google News articles for a query, with publisher and publication time. */
  news(query: string, params: NewsParams = {}): Promise<NewsSearchResponse> {
    return this.#run(searchCall('/v1/search/news', { query }, params));
  }

  newsHtml(query: string, params: TabHtmlParams = {}): Promise<HtmlPage> {
    return this.#run(searchCall('/v1/search/news', { query }, params, true));
  }

  /** About a hundred Google Images results, each with its address, size and page. */
  images(query: string, params: ImagesParams = {}): Promise<ImagesSearchResponse> {
    return this.#run(searchCall('/v1/search/images', { query }, params));
  }

  imagesHtml(query: string, params: Omit<ImagesParams, 'format'> = {}): Promise<HtmlPage> {
    return this.#run(searchCall('/v1/search/images', { query }, params, true));
  }

  /** Google Videos results, with platform, channel, age and length. */
  videos(query: string, params: VideosParams = {}): Promise<VideosSearchResponse> {
    return this.#run(searchCall('/v1/search/videos', { query }, params));
  }

  videosHtml(query: string, params: Omit<VideosParams, 'format'> = {}): Promise<HtmlPage> {
    return this.#run(searchCall('/v1/search/videos', { query }, params, true));
  }

  // Account (free)

  /** Searches, successes, failures and credits over a period. */
  usage(params: PeriodParams = {}): Promise<UsageResponse> {
    return this.#run({ method: 'GET', path: '/v1/usage', query: period(params), signal: params.signal });
  }

  /** One page of your searches, one row each. `next_cursor` leads to the next page. */
  usageExport(params: ExportParams = {}): Promise<ExportResponse> {
    return this.#run({
      method: 'GET',
      path: '/v1/usage/export',
      query: { format: 'json', ...period(params), cursor: params.cursor, limit: params.limit, order: params.order },
      signal: params.signal,
    });
  }

  /** Every search of the period, following `next_cursor`: `for await (const row of client.iterUsage())`. */
  async *iterUsage(params: Omit<ExportParams, 'cursor'> = {}): AsyncGenerator<Search> {
    let cursor: string | undefined;
    do {
      const page = await this.usageExport({ limit: 1000, ...params, cursor });
      yield* page.searches;
      cursor = page.next_cursor ?? undefined;
    } while (cursor);
  }

  /** Your concurrency and per-minute limits, and what is in use now. */
  limits(options: { signal?: AbortSignal } = {}): Promise<ClientLimitsResponse> {
    return this.#run({ method: 'GET', path: '/v1/limits', signal: options.signal });
  }

  // Sending

  async #run<T>(call: Call): Promise<T> {
    const requestId = call.body?.request_id as string | undefined;
    for (let attempt = 0; ; attempt++) {
      let response: Response;
      try {
        response = await this.#send(call);
      } catch (error) {
        if (call.signal?.aborted) throw error;
        if (attempt >= this.maxRetries) throw connectionError(error, requestId);
        await sleep(backoff(attempt));
        continue;
      }
      if (response.ok) {
        if (call.html) {
          return {
            html: await response.text(),
            searchId: response.headers.get('x-search-id'),
            verdict: response.headers.get('x-verdict'),
          } satisfies HtmlPage as T;
        }
        return (await response.json()) as T;
      }
      const body = await readBody(response);
      const wait = attempt >= this.maxRetries ? undefined : retryWait(attempt, response, body);
      if (wait === undefined) throw apiError(response, body, requestId);
      await sleep(wait);
    }
  }

  async #send(call: Call): Promise<Response> {
    const url = new URL(this.baseURL + call.path);
    for (const [key, value] of Object.entries(call.query ?? {})) {
      if (value !== undefined) url.searchParams.set(key, String(value));
    }
    const timeout = AbortSignal.timeout(call.timeout ?? this.timeout);
    const signal = call.signal ? anySignal([call.signal, timeout]) : timeout;
    return this.#fetch(url, {
      method: call.method,
      headers: {
        'X-API-Key': this.#apiKey,
        Accept: 'application/json',
        ...(call.body ? { 'Content-Type': 'application/json' } : {}),
        ...(isBrowser() ? {} : { 'User-Agent': `scrapebeaver-js/${VERSION}` }),
      },
      body: call.body ? JSON.stringify(call.body) : undefined,
      signal,
    });
  }
}

function searchCall(
  path: string,
  required: Record<string, unknown>,
  params: RequestOptions & object,
  html = false,
): Call {
  const { timeout, signal, extraBody, ...rest } = params as RequestOptions & Record<string, unknown>;
  const body = compact({ ...rest, ...required, ...extraBody });
  if (html) body.format = 'html';
  else if (body.format === 'json') delete body.format;
  body.request_id ??= randomId();
  return { method: 'POST', path, body, html, timeout, signal };
}

function queryOrUrl(p: { query?: string | null; url?: string | null }): Record<string, unknown> {
  const hasQuery = p.query != null;
  const hasUrl = p.url != null;
  if (hasQuery === hasUrl) throw new TypeError('pass a query or a url, not both');
  return hasQuery ? { query: p.query } : { url: p.url };
}

function period(p: PeriodParams): Record<string, string | undefined> {
  const iso = (v: string | Date | undefined) => (v instanceof Date ? v.toISOString() : v);
  return { since: p.since, from: iso(p.from), to: iso(p.to) };
}

function compact(values: Record<string, unknown>): Record<string, unknown> {
  return Object.fromEntries(Object.entries(values).filter(([, v]) => v !== undefined && v !== null));
}

function retryWait(attempt: number, response: Response, body: unknown): number | undefined {
  const status = response.status;
  if (status === 503) {
    const after = seconds(response.headers.get('retry-after'));
    return after === undefined ? undefined : Math.min(after * 1000, UNAVAILABLE_WAIT_MAX_MS);
  }
  if (status === 429) {
    const b = body as { limit?: string; retry_after?: number } | undefined;
    if (b?.limit !== 'concurrency' && b?.limit !== 'rate') return undefined;
    const after = seconds(b.retry_after) ?? seconds(response.headers.get('retry-after'));
    return Math.min(after === undefined ? backoff(attempt) : after * 1000, LIMIT_WAIT_MAX_MS);
  }
  // A retry of ours found the first attempt still running under the same request_id.
  if (status === 409 && attempt > 0) return backoff(attempt);
  return undefined;
}

function apiError(response: Response, body: unknown, requestId: string | undefined): ScrapeBeaverError {
  const status = response.status;
  const detail = (body as { detail?: unknown } | undefined)?.detail;
  let message = `${status} ${typeof detail === 'string' ? detail : response.statusText || 'error'}`;
  const options = { status, body, requestId };
  switch (status) {
    case 401:
    case 403:
      return new AuthenticationError(message, options);
    case 402:
      return new InsufficientCreditsError(message, options);
    case 429:
      return new RateLimitError(message, options);
    case 409:
      return new ConflictError(message, options);
    case 400:
    case 404:
    case 422:
      if (Array.isArray(detail)) {
        message = `${status} invalid request: ${detail
          .map((d: { loc?: unknown[]; msg?: string }) => `${(d.loc ?? []).slice(1).join('.')}: ${d.msg}`)
          .join('; ')}`;
      }
      return new InvalidRequestError(message, options);
    case 502: {
      const verdict = (body as { search_metadata?: { verdict?: string } } | undefined)?.search_metadata?.verdict;
      return new SearchFailedError(`502 Google did not return the page (${verdict ?? 'no verdict'}); not billed`, options);
    }
    case 503:
      return new ServiceUnavailableError(message, {
        ...options,
        retryAfter: seconds(response.headers.get('retry-after')),
      });
    default:
      return new ScrapeBeaverError(message, options);
  }
}

function connectionError(error: unknown, requestId: string | undefined): APIConnectionError {
  const timedOut = error instanceof Error && (error.name === 'TimeoutError' || error.name === 'AbortError');
  return timedOut
    ? new APITimeoutError('no answer in time', { requestId, cause: error })
    : new APIConnectionError(`could not reach the API: ${String(error)}`, { requestId, cause: error });
}

async function readBody(response: Response): Promise<unknown> {
  const text = await response.text().catch(() => '');
  try {
    return text ? JSON.parse(text) : undefined;
  } catch {
    return text;
  }
}

function seconds(value: unknown): number | undefined {
  if (value === null || value === undefined || value === '') return undefined;
  const n = Number(value);
  return Number.isFinite(n) ? n : undefined;
}

function backoff(attempt: number): number {
  return Math.min(BACKOFF_MAX_MS, BACKOFF_BASE_MS * 2 ** attempt) * (0.5 + Math.random() / 2);
}

/** Replaced in tests. */
export const timers = { sleep: (ms: number) => new Promise<void>((resolve) => setTimeout(resolve, ms)) };
const sleep = (ms: number) => timers.sleep(ms);

function anySignal(signals: AbortSignal[]): AbortSignal {
  const any = (AbortSignal as unknown as { any?: (s: AbortSignal[]) => AbortSignal }).any;
  if (any) return any(signals);
  const controller = new AbortController();
  for (const s of signals) {
    if (s.aborted) controller.abort(s.reason);
    else s.addEventListener('abort', () => controller.abort(s.reason), { once: true });
  }
  return controller.signal;
}

function randomId(): string {
  const c = globalThis.crypto as Crypto | undefined;
  if (c?.randomUUID) return c.randomUUID();
  return 'xxxxxxxx-xxxx-4xxx-yxxx-xxxxxxxxxxxx'.replace(/[xy]/g, (ch) => {
    const r = (Math.random() * 16) | 0;
    return (ch === 'x' ? r : (r & 0x3) | 0x8).toString(16);
  });
}

function env(name: string): string | undefined {
  const value = (globalThis as { process?: { env?: Record<string, string | undefined> } }).process?.env?.[name];
  return value || undefined;
}

function isBrowser(): boolean {
  return typeof (globalThis as { window?: unknown }).window !== 'undefined';
}
