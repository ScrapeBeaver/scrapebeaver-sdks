import { afterEach, beforeEach, describe, expect, it } from 'vitest';
import {
  APITimeoutError,
  AuthenticationError,
  ConflictError,
  InsufficientCreditsError,
  InvalidRequestError,
  RateLimitError,
  ScrapeBeaver,
  SearchFailedError,
  ServiceUnavailableError,
  VERSION,
} from '../src/index.js';
import { timers } from '../src/client.js';

const BASE = 'https://api.scrapebeaver.com';
const PAGE = {
  search_metadata: { id: 's-1', status: 'Success', verdict: 'ok', total_time_taken: 1.2 },
  search_parameters: { engine: 'google', q: 'coffee' },
  search_information: { total_results: 100 },
  organic_results: [{ position: 1, title: 'Coffee', link: 'https://example.com/' }],
  organic_success: true,
  pagination: { current: 1, next_start: 10 },
};

type Answer = Response | Error;
interface Sent { url: URL; init: RequestInit; body: Record<string, unknown> | undefined }

function json(status: number, body: unknown, headers: Record<string, string> = {}): Response {
  return new Response(JSON.stringify(body), { status, headers: { 'content-type': 'application/json', ...headers } });
}

function fake(...answers: Answer[]) {
  const sent: Sent[] = [];
  const f = (async (input: URL | RequestInfo, init: RequestInit = {}) => {
    sent.push({ url: new URL(String(input)), init, body: init.body ? JSON.parse(String(init.body)) : undefined });
    const answer = answers.length > 1 ? answers.shift()! : answers[0]!;
    if (answer instanceof Error) throw answer;
    return answer.clone();
  }) as typeof fetch;
  return { sent, fetch: f };
}

let waits: number[];
const realSleep = timers.sleep;
beforeEach(() => {
  waits = [];
  timers.sleep = async (ms: number) => void waits.push(ms);
  delete process.env.SCRAPEBEAVER_API_KEY;
  delete process.env.SCRAPEBEAVER_KEY;
  delete process.env.SCRAPEBEAVER_BASE_URL;
});
afterEach(() => {
  timers.sleep = realSleep;
});

const client = (f: typeof fetch, maxRetries?: number) => new ScrapeBeaver({ apiKey: 'test-key', fetch: f, maxRetries });

describe('search', () => {
  it('sends the API names and returns the page', async () => {
    const f = fake(json(200, PAGE));
    const page = await client(f.fetch).search('coffee', { country: 'GB', time_range: 'week', pages: 2 });
    expect(page.organic_results[0]!.link).toBe('https://example.com/');
    const { request_id, ...rest } = f.sent[0]!.body!;
    expect(rest).toEqual({ query: 'coffee', country: 'GB', time_range: 'week', pages: 2 });
    expect(String(request_id)).toHaveLength(36);
    const headers = f.sent[0]!.init.headers as Record<string, string>;
    expect(headers['X-API-Key']).toBe('test-key');
    expect(headers['User-Agent']).toBe(`scrapebeaver-js/${VERSION}`);
    expect(f.sent[0]!.url.href).toBe(`${BASE}/v1/search/light`);
  });

  it('takes a url instead of a query, but not both', async () => {
    const f = fake(json(200, PAGE));
    await client(f.fetch).search({ url: 'https://www.google.com/search?q=coffee' });
    expect(f.sent[0]!.body!.url).toBe('https://www.google.com/search?q=coffee');
    expect(() => client(f.fetch).search({ query: 'a', url: 'b' } as never)).toThrow(TypeError);
  });

  it('passes extra parameters and keeps a given request_id', async () => {
    const f = fake(json(200, PAGE));
    await client(f.fetch).search('coffee', { extraBody: { google_domain: 'google.co.uk' }, request_id: 'mine' });
    expect(f.sent[0]!.body).toEqual({ query: 'coffee', google_domain: 'google.co.uk', request_id: 'mine' });
  });

  it('returns the HTML page and its headers', async () => {
    const f = fake(new Response('<html>coffee</html>', { status: 200, headers: { 'x-search-id': 's-9', 'x-verdict': 'ok' } }));
    const page = await client(f.fetch).searchHtml('coffee');
    expect(page).toEqual({ html: '<html>coffee</html>', searchId: 's-9', verdict: 'ok' });
    expect(f.sent[0]!.body!.format).toBe('html');
  });
});

describe('retries', () => {
  it('waits out a 503 with Retry-After and reuses the request_id', async () => {
    const f = fake(json(503, { detail: 'busy' }, { 'retry-after': '2' }), json(200, PAGE));
    await client(f.fetch).search('coffee');
    expect(waits).toEqual([2000]);
    expect(new Set(f.sent.map((s) => s.body!.request_id)).size).toBe(1);
    expect(f.sent).toHaveLength(2);
  });

  it('a 503 without Retry-After is final', async () => {
    const f = fake(json(503, { detail: 'no ready profile' }));
    const e = await client(f.fetch).search('coffee').catch((x) => x);
    expect(e).toBeInstanceOf(ServiceUnavailableError);
    expect(e.retryAfter).toBeUndefined();
    expect(e.detail).toBe('no ready profile');
  });

  it('waits out the rate limit', async () => {
    const f = fake(json(429, { detail: 'x', limit: 'rate', allowed: 60, retry_after: 7 }), json(200, PAGE));
    await client(f.fetch).search('coffee');
    expect(waits).toEqual([7000]);
  });

  it('raises the monthly limit at once', async () => {
    const f = fake(json(429, { detail: 'used', limit: 'monthly', allowed: 100, retry_after: 99999 }));
    const e = await client(f.fetch).search('coffee').catch((x) => x);
    expect(e).toBeInstanceOf(RateLimitError);
    expect([e.limit, e.allowed, f.sent.length]).toEqual(['monthly', 100, 1]);
  });

  it('retries connection errors; a 409 after one means the first is still running', async () => {
    const f = fake(new TypeError('fetch failed'), json(409, { detail: 'still running' }), json(200, PAGE));
    await client(f.fetch).search('coffee');
    expect(f.sent).toHaveLength(3);
    expect(waits).toHaveLength(2);
  });

  it('stops at maxRetries', async () => {
    const timeout = new DOMException('timed out', 'TimeoutError');
    const f = fake(timeout as unknown as Error);
    await expect(client(f.fetch, 1).search('coffee')).rejects.toBeInstanceOf(APITimeoutError);
    expect(f.sent).toHaveLength(2);
  });
});

describe('errors', () => {
  it('402', async () => {
    const f = fake(json(402, { detail: 'credits used', limit: 'credits', balance: 0 }));
    const e = await client(f.fetch).search('coffee').catch((x) => x);
    expect(e).toBeInstanceOf(InsufficientCreditsError);
    expect([e.balance, e.status, typeof e.requestId]).toEqual([0, 402, 'string']);
  });

  it('502 carries the answer and is not retried', async () => {
    const failed = {
      search_metadata: { id: 'n-1', status: 'Error', verdict: 'captcha', total_time_taken: 3 },
      search_parameters: { q: 'coffee' },
      news_results: [],
      pagination: { current: 1 },
    };
    const f = fake(json(502, failed));
    const e = await client(f.fetch).news('coffee').catch((x) => x);
    expect(e).toBeInstanceOf(SearchFailedError);
    expect(e.verdict).toBe('captcha');
    expect(e.response.news_results).toEqual([]);
    expect(f.sent).toHaveLength(1);
  });

  it('422 lists what is wrong', async () => {
    const f = fake(json(422, { detail: [{ loc: ['body', 'start'], msg: 'Input should be a multiple of 10' }] }));
    const e = await client(f.fetch).search('coffee', { start: 5 }).catch((x) => x);
    expect(e).toBeInstanceOf(InvalidRequestError);
    expect(e.message).toBe('422 invalid request: start: Input should be a multiple of 10');
  });

  it('401', async () => {
    const f = fake(json(401, { detail: 'Invalid API key' }));
    await expect(client(f.fetch).limits()).rejects.toBeInstanceOf(AuthenticationError);
  });

  it('409 on a first attempt is raised', async () => {
    const f = fake(json(409, { detail: 'used for another search' }));
    await expect(client(f.fetch).search('coffee', { request_id: 'reused' })).rejects.toBeInstanceOf(ConflictError);
  });
});

describe('the rest', () => {
  it('resolve takes the search itself and waits long enough', async () => {
    const f = fake(json(200, { id: 's-1', status: 'complete', retry_after: null, links: [] }));
    await client(f.fetch).resolve(PAGE, { wait: true });
    expect(f.sent[0]!.body).toEqual({ id: 's-1', wait: true });
  });

  it('iterUsage follows the cursor', async () => {
    const row = { request_id: 'r', query: 'q' };
    const f = fake(
      json(200, { period: {}, searches: [row, row], next_cursor: 'c2' }),
      json(200, { period: {}, searches: [row], next_cursor: null }),
    );
    const rows = [];
    for await (const r of client(f.fetch).iterUsage({ since: '7d' })) rows.push(r);
    expect(rows).toHaveLength(3);
    expect(f.sent[1]!.url.searchParams.get('cursor')).toBe('c2');
    expect(f.sent[0]!.url.searchParams.get('since')).toBe('7d');
  });

  it('no key fails at once and says where to get one', () => {
    expect(() => new ScrapeBeaver()).toThrow(/SCRAPEBEAVER_API_KEY/);
  });

  it('key and base URL from the environment', async () => {
    process.env.SCRAPEBEAVER_KEY = 'from-env';
    process.env.SCRAPEBEAVER_BASE_URL = 'https://dev.example.com/';
    const f = fake(json(200, { enforced: false, account: {}, tiers: {} }));
    await new ScrapeBeaver({ fetch: f.fetch }).limits();
    expect(f.sent[0]!.url.href).toBe('https://dev.example.com/v1/limits');
    expect((f.sent[0]!.init.headers as Record<string, string>)['X-API-Key']).toBe('from-env');
  });
});
