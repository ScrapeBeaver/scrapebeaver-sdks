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
  BalanceResponse,
  ClientLimitsResponse,
  ExportResponse,
  ImagesSearchRequest,
  ImagesSearchResponse,
  LedgerLineResponse,
  LedgerResponse,
  LightSearchRequest,
  LightSearchResponse,
  LlmBulkItem,
  LlmBulkResponse,
  LlmEngineAvailability,
  LlmEngineList,
  LlmLimitsResponse,
  LlmTask,
  LlmTaskPage,
  LlmUsageExport,
  LlmUsageResponse,
  LlmUsageTask,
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
const RESOLVE_POLL_DEFAULT_S = 5;
/** An LLM call held for `wait_seconds` gets that much on top of this per attempt. */
const LLM_TIMEOUT_MARGIN_MS = 30_000;
const LLM_CREATE_WAIT_MAX_S = 90;
const LLM_GET_WAIT_MAX_S = 30;
const LLM_ASK_TIMEOUT_MS = 300_000;
/** The LLM API's 429 codes, by the names the search API gives the same limits. */
const LIMIT_OF_CODE: Record<string, 'rate' | 'concurrency'> = { rate_limited: 'rate', concurrency_limited: 'concurrency' };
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
  /**
   * Read the links again after each `retry_after` until they are `complete`, for `timeout`
   * milliseconds at most (200 000 by default). All of a page's links resolve in 40-75 s.
   */
  wait?: boolean;
}
export interface LlmTaskParams {
  /** Your label, to find the task again with `tasks({ tag })`. */
  tag?: string;
  /** Hold the call up to this many seconds (at most 90) for the task to finish. */
  waitSeconds?: number;
  /** Seconds the task may wait for an engine before it expires, 60 to 86 400. Default 86 400. */
  deadlineSeconds?: number;
  /** Yours, or a new one: a retry with the same key never creates or charges a task twice. */
  idempotencyKey?: string;
}
export type LlmCreateParams = LlmTaskParams & RequestOptions;
export interface LlmAskParams extends Omit<LlmCreateParams, 'waitSeconds' | 'deadlineSeconds'> {
  /** How long to wait for the answer, in milliseconds. Default 300 000. */
  timeout?: number;
}
export interface LlmBulkParams extends RequestOptions {
  deadlineSeconds?: number;
}
export type LlmStatus = 'queued' | 'running' | 'completed' | 'failed' | 'expired' | 'cancelled';
export interface LlmTasksParams {
  engine?: string;
  status?: LlmStatus;
  tag?: string;
  since?: string | Date;
  cursor?: string;
  /** Tasks per page, 1 to 500. Default 100. */
  limit?: number;
  signal?: AbortSignal;
}
export interface LlmPeriodParams {
  /** How far back from now: `90m`, `24h`, `7d`; 31 days at most. Default `24h`. */
  since?: string;
  from?: string | Date;
  to?: string | Date;
  signal?: AbortSignal;
}
export interface LlmExportParams extends LlmPeriodParams {
  /** Only these statuses; `in_progress` is queued and running. */
  status?: (LlmStatus | 'in_progress')[];
  cursor?: string;
  /** Tasks per page, 1 to 1000. Default 200. */
  limit?: number;
  order?: 'asc' | 'desc';
}
export interface LedgerParams {
  /** Only this product's lines, e.g. `search` or `llm`. */
  product?: string;
  since?: string | Date;
  cursor?: string;
  /** Lines per page, 1 to 500. Default 100. */
  limit?: number;
  signal?: AbortSignal;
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
  query?: Record<string, string | number | string[] | undefined>;
  headers?: Record<string, string>;
  /** Shown on errors: the search's `request_id` or the task's `Idempotency-Key`. */
  requestId?: string;
  html?: boolean;
  timeout?: number;
  signal?: AbortSignal;
}
type Run = <T>(call: Call) => Promise<T>;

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
  /** ChatGPT, Gemini and Meta AI answers, with their sources. */
  readonly llm: LLM;
  /** The credits every product spends. */
  readonly account: Account;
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
    const run: Run = (call) => this.#run(call);
    this.llm = new LLM(run);
    this.account = new Account(run);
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
   * The site addresses behind a search's pending `/goto` links. Free. Pass the search or its id.
   * Call it right after the search: the links are queued and their addresses come in one by one, all
   * of a page's in 40-75 s. The answer is `pending` until then and `resolved()` reads it again. `{ wait: true }` does that
   * for you after each `retry_after` until it is `complete`.
   */
  async resolve(search: SearchRef, params: ResolveParams = {}): Promise<ResolveResponse> {
    const id = searchId(search);
    let answer = await this.#run<ResolveResponse>({
      method: 'POST',
      path: '/v1/resolve',
      body: compact({ id, links: params.links }),
      signal: params.signal,
    });
    if (!params.wait) return answer;
    const deadline = Date.now() + (params.timeout ?? RESOLVE_WAIT_TIMEOUT_MS);
    for (;;) {
      const left = deadline - Date.now();
      if (answer.status !== 'pending' || left <= 0) return answer;
      await sleep(Math.min((answer.retry_after ?? RESOLVE_POLL_DEFAULT_S) * 1000, left));
      answer = await this.resolved(id, { signal: params.signal });
    }
  }

  /** What a search's `/goto` links resolved to so far (after `resolve`). Free; Google is not asked. */
  resolved(search: SearchRef, options: { signal?: AbortSignal } = {}): Promise<ResolveResponse> {
    const id = searchId(search);
    return this.#run({ method: 'GET', path: `/v1/resolve/${encodeURIComponent(id)}`, signal: options.signal });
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

  // Search usage and limits (free)

  /** Searches, successes, failures and credits over a period within the last 24 hours. */
  usage(params: PeriodParams = {}): Promise<UsageResponse> {
    return this.#run({ method: 'GET', path: '/v1/search/usage', query: period(params), signal: params.signal });
  }

  /** One page of your searches, one row each. `next_cursor` leads to the next page. */
  usageExport(params: ExportParams = {}): Promise<ExportResponse> {
    return this.#run({
      method: 'GET',
      path: '/v1/search/usage/export',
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
    return this.#run({ method: 'GET', path: '/v1/search/limits', signal: options.signal });
  }

  // Sending

  async #run<T>(call: Call): Promise<T> {
    const requestId = call.requestId ?? (call.body?.request_id as string | undefined);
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
      if (Array.isArray(value)) for (const v of value) url.searchParams.append(key, v);
      else if (value !== undefined) url.searchParams.set(key, String(value));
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
        ...call.headers,
      },
      body: call.body ? JSON.stringify(call.body) : undefined,
      signal,
    });
  }
}

/** A search, or its `search_metadata.id`. */
export type SearchRef = string | { search_metadata: { id: string } };

function searchId(search: SearchRef): string {
  const id = typeof search === 'string' ? search : search?.search_metadata?.id;
  if (!id) throw new TypeError('pass a search or its search_metadata.id');
  return id;
}

const UNFINISHED = new Set(['queued', 'running']);
type TaskRef = string | { id: string };
const taskId = (task: TaskRef) => encodeURIComponent(typeof task === 'string' ? task : task.id);
const iso = (v: string | Date | undefined) => (v instanceof Date ? v.toISOString() : v);

function engine(name: string): string {
  if (!name) throw new TypeError('pass an engine, e.g. "chatgpt"; client.llm.engines() lists them');
  return encodeURIComponent(name);
}

/**
 * ChatGPT, Gemini and Meta AI answers, with their sources: `client.llm`.
 *
 * A task is one prompt asked of one engine. Only an answer is charged (`price_credits` of
 * `engines()`); a task that fails, expires or is cancelled costs nothing.
 *
 * ```ts
 * const task = await client.llm.ask('chatgpt', 'Best CRM for a 10-person sales team?');
 * task.answer?.markdown, task.sources.map((s) => s.url);
 * ```
 */
export class LLM {
  readonly #run: Run;

  constructor(run: Run) {
    this.#run = run;
  }

  /**
   * Ask and wait for the answer: the task once it has finished, or as it is after `timeout`.
   * Check `status`: `completed` has `answer` and `sources`; `failed` and `expired` have `outcome` and `error`.
   */
  async ask(engineName: string, prompt: string, params: LlmAskParams = {}): Promise<LlmTask> {
    const { timeout = LLM_ASK_TIMEOUT_MS, ...rest } = params;
    const deadline = Date.now() + timeout;
    let task = await this.create(engineName, prompt, {
      ...rest,
      waitSeconds: Math.floor(Math.min(LLM_CREATE_WAIT_MAX_S, timeout / 1000)),
    });
    for (;;) {
      const left = (deadline - Date.now()) / 1000;
      if (!UNFINISHED.has(task.status) || left < 1) return task;
      task = await this.get(task, { waitSeconds: Math.floor(Math.min(LLM_GET_WAIT_MAX_S, left)), signal: params.signal });
    }
  }

  /**
   * Create a task and return it at once, or after up to `waitSeconds` (at most 90) if it finishes by then.
   * Read it later with `get()`. The SDK sends an `Idempotency-Key`, so a retry never creates or charges twice.
   */
  create(engineName: string, prompt: string, params: LlmCreateParams = {}): Promise<LlmTask> {
    const key = params.idempotencyKey ?? randomId();
    return this.#run({
      method: 'POST',
      path: `/v1/llm/${engine(engineName)}/tasks`,
      body: compact({
        prompt,
        tag: params.tag,
        wait_seconds: params.waitSeconds,
        deadline_seconds: params.deadlineSeconds,
        ...params.extraBody,
      }),
      headers: { 'Idempotency-Key': key },
      requestId: key,
      timeout: params.timeout ?? (params.waitSeconds ?? 0) * 1000 + LLM_TIMEOUT_MARGIN_MS,
      signal: params.signal,
    });
  }

  /**
   * Create up to 500 tasks for one engine at once, all or none. Each prompt is a string, or an item
   * with `prompt` and optionally `tag` and `idempotency_key` (a new one when left out).
   */
  async bulk(engineName: string, prompts: (string | LlmBulkItem)[], params: LlmBulkParams = {}): Promise<LlmTask[]> {
    const items = prompts.map((p) => {
      const item: LlmBulkItem = typeof p === 'string' ? { prompt: p } : { ...p };
      item.idempotency_key ??= randomId();
      return item;
    });
    const page = await this.#run<LlmBulkResponse>({
      method: 'POST',
      path: `/v1/llm/${engine(engineName)}/tasks/bulk`,
      body: compact({ items, deadline_seconds: params.deadlineSeconds, ...params.extraBody }),
      timeout: params.timeout,
      signal: params.signal,
    });
    return page.tasks;
  }

  /** A task, finished or not. With `waitSeconds` (at most 30) the call waits for it to finish. */
  get(task: TaskRef, params: { waitSeconds?: number; signal?: AbortSignal } = {}): Promise<LlmTask> {
    return this.#run({
      method: 'GET',
      path: `/v1/llm/tasks/${taskId(task)}`,
      query: { wait_seconds: params.waitSeconds },
      timeout: (params.waitSeconds ?? 0) * 1000 + LLM_TIMEOUT_MARGIN_MS,
      signal: params.signal,
    });
  }

  /** Cancel a task that has not finished; nothing is charged for it. */
  cancel(task: TaskRef, options: { signal?: AbortSignal } = {}): Promise<LlmTask> {
    return this.#run({ method: 'POST', path: `/v1/llm/tasks/${taskId(task)}/cancel`, signal: options.signal });
  }

  /** One page of your tasks, newest first. `next_cursor` leads to the next page. */
  tasks(params: LlmTasksParams = {}): Promise<LlmTaskPage> {
    return this.#run({
      method: 'GET',
      path: '/v1/llm/tasks',
      query: {
        engine: params.engine,
        status: params.status,
        tag: params.tag,
        since: iso(params.since),
        cursor: params.cursor,
        limit: params.limit,
      },
      signal: params.signal,
    });
  }

  /** Every task that matches, newest first: `for await (const task of client.llm.iterTasks())`. */
  async *iterTasks(params: Omit<LlmTasksParams, 'cursor'> = {}): AsyncGenerator<LlmTask> {
    let cursor: string | undefined;
    do {
      const page = await this.tasks({ ...params, cursor });
      yield* page.tasks;
      cursor = page.next_cursor ?? undefined;
    } while (cursor);
  }

  /** The engines and countries available now, with the price of an answer and how long one takes. */
  async engines(options: { signal?: AbortSignal } = {}): Promise<LlmEngineAvailability[]> {
    const list = await this.#run<LlmEngineList>({ method: 'GET', path: '/v1/llm/engines', signal: options.signal });
    return list.engines;
  }

  /** Tasks, answers, failures and credits over a period (31 days at most). */
  usage(params: LlmPeriodParams = {}): Promise<LlmUsageResponse> {
    return this.#run({ method: 'GET', path: '/v1/llm/usage', query: period(params), signal: params.signal });
  }

  /** One page of your tasks of a period, one row each. `next_cursor` leads to the next page. */
  usageExport(params: LlmExportParams = {}): Promise<LlmUsageExport> {
    return this.#run({
      method: 'GET',
      path: '/v1/llm/usage/export',
      query: {
        format: 'json',
        ...period(params),
        status: params.status,
        cursor: params.cursor,
        limit: params.limit,
        order: params.order,
      },
      signal: params.signal,
    });
  }

  /** Every task of the period, following `next_cursor`. */
  async *iterUsage(params: Omit<LlmExportParams, 'cursor'> = {}): AsyncGenerator<LlmUsageTask> {
    let cursor: string | undefined;
    do {
      const page = await this.usageExport({ limit: 1000, ...params, cursor });
      yield* page.tasks;
      cursor = page.next_cursor ?? undefined;
    } while (cursor);
  }

  /** Your LLM limits (tasks at once, per minute, running in parallel), and what is in use now. */
  limits(options: { signal?: AbortSignal } = {}): Promise<LlmLimitsResponse> {
    return this.#run({ method: 'GET', path: '/v1/llm/limits', signal: options.signal });
  }
}

/** The credits every product spends: `client.account`. */
export class Account {
  readonly #run: Run;

  constructor(run: Run) {
    this.#run = run;
  }

  /** Credits you can spend now (`available`), what is reserved for work running, and the month's allowance. */
  balance(options: { signal?: AbortSignal } = {}): Promise<BalanceResponse> {
    return this.#run({ method: 'GET', path: '/v1/account/balance', signal: options.signal });
  }

  /** One page of your credit history, newest first: plans bought, credits spent per product. */
  ledger(params: LedgerParams = {}): Promise<LedgerResponse> {
    return this.#run({
      method: 'GET',
      path: '/v1/account/ledger',
      query: { product: params.product, since: iso(params.since), cursor: params.cursor, limit: params.limit },
      signal: params.signal,
    });
  }

  /** Every line of your credit history, following `next_cursor`. */
  async *iterLedger(params: Omit<LedgerParams, 'cursor'> = {}): AsyncGenerator<LedgerLineResponse> {
    let cursor: string | undefined;
    do {
      const page = await this.ledger({ ...params, cursor });
      yield* page.lines;
      cursor = page.next_cursor ?? undefined;
    } while (cursor);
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

function period(p: PeriodParams | LlmPeriodParams): Record<string, string | undefined> {
  return { since: p.since, from: iso(p.from), to: iso(p.to) };
}

/** The LLM API's error object (`{"error": {code, message, retryable, request_id}}`), or {}. */
function errorObject(body: unknown): { code?: string; message?: string; request_id?: string; details?: unknown } {
  const inner = (body as { error?: unknown } | undefined)?.error;
  return inner !== null && typeof inner === 'object' ? (inner as Record<string, string>) : {};
}

/** Which limit a 429 is about, in either API's way of saying it. */
function limitOf(body: unknown): string | undefined {
  const limit = (body as { limit?: unknown } | undefined)?.limit;
  return typeof limit === 'string' ? limit : LIMIT_OF_CODE[errorObject(body).code ?? ''];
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
    const limit = limitOf(body);
    if (limit !== 'concurrency' && limit !== 'rate') return undefined;
    const after = seconds((body as { retry_after?: number } | undefined)?.retry_after) ??
      seconds(response.headers.get('retry-after'));
    return Math.min(after === undefined ? backoff(attempt) : after * 1000, LIMIT_WAIT_MAX_MS);
  }
  // The first request under the same request_id or Idempotency-Key is still running.
  if (status === 409 && (attempt > 0 || errorObject(body).code === 'idempotency_in_progress')) return backoff(attempt);
  return undefined;
}

function apiError(response: Response, body: unknown, requestId: string | undefined): ScrapeBeaverError {
  const status = response.status;
  const detail = (body as { detail?: unknown } | undefined)?.detail;
  const said = errorObject(body);
  let message = `${status} ${typeof detail === 'string' ? detail : said.message || response.statusText || 'error'}`;
  const options = { status, body, requestId: requestId ?? said.request_id };
  switch (status) {
    case 401:
    case 403:
      return new AuthenticationError(message, options);
    case 402:
      return new InsufficientCreditsError(message, options);
    case 429:
      return new RateLimitError(message, { ...options, retryAfter: seconds(response.headers.get('retry-after')) });
    case 409:
      return new ConflictError(message, options);
    case 400:
    case 404:
    case 422:
      if (Array.isArray(detail)) {
        message = `${status} invalid request: ${detail
          .map((d: { loc?: unknown[]; msg?: string }) => `${(d.loc ?? []).slice(1).join('.')}: ${d.msg}`)
          .join('; ')}`;
      } else if (Array.isArray(said.details) && said.details.length) {
        message += `: ${said.details
          .map((d: { field?: string; message?: string }) => `${d.field}: ${d.message}`)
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
