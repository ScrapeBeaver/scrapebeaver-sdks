// Against the real API: every method once, the errors a caller meets, and the retry guarantee.
// Runs only with `npm run test:live` and SCRAPEBEAVER_API_KEY set; spends about 10 credits.
import { randomUUID } from 'node:crypto';
import { beforeAll, describe, expect, it } from 'vitest';
import {
  APIConnectionError,
  APITimeoutError,
  AuthenticationError,
  ConflictError,
  InvalidRequestError,
  ScrapeBeaver,
  type LightSearchResponse,
} from '../src/index.js';

const KEY = process.env.SCRAPEBEAVER_API_KEY ?? process.env.SCRAPEBEAVER_KEY;
const live = describe.skipIf(!process.env.SCRAPEBEAVER_LIVE || !KEY);

const isWebAddress = (link: string) => {
  const url = new URL(link);
  return (url.protocol === 'https:' || url.protocol === 'http:') && url.host !== '';
};
const isGoogleWrapper = (link: string) => ['/url', '/goto'].includes(new URL(link).pathname);

live('live API', { timeout: 120_000 }, () => {
  // Made in beforeAll: the body of a skipped describe still runs, and without a key the client throws.
  let client: ScrapeBeaver;
  let page: LightSearchResponse;

  beforeAll(async () => {
    client = new ScrapeBeaver();
    page = await client.search('best crm software', { country: 'US', locale: 'en' });
  }, 120_000);

  it('limits and usage', async () => {
    const [limits, usage] = await Promise.all([client.limits(), client.usage({ since: '24h' })]);
    expect(typeof limits.enforced).toBe('boolean');
    expect(usage.searches).toBeGreaterThanOrEqual(0);
  });

  it('usage reaches back 24 hours only', async () => {
    await expect(client.usage({ since: '7d' })).rejects.toBeInstanceOf(InvalidRequestError);
  });

  it('usage export pages and iterates', async () => {
    // `page` and a second search make sure there are searches in the last 24 hours to export.
    await client.search('crm for startups', { country: 'US' });
    const first = await client.usageExport({ since: '24h', limit: 1 });
    expect(first.searches).toHaveLength(1);
    expect(first.next_cursor).toBeTruthy();
    const rows = [];
    for await (const row of client.iterUsage({ since: '24h', limit: 1 })) {
      rows.push(row);
      if (rows.length === 2) break; // crosses a page boundary
    }
    expect(rows).toHaveLength(2);
    expect(rows.every((r) => r.query && r.requested_at)).toBe(true);
  });

  it('search is typed and its links are addresses', () => {
    expect(page.search_metadata.status).toBe('Success');
    expect(page.organic_success).toBe(true);
    for (const result of page.organic_results) {
      expect(result.position).toBeGreaterThanOrEqual(1);
      expect(isWebAddress(result.link)).toBe(true);
      // Either the site's address, or Google's /goto wrapper that `resolve` turns into it.
      const host = new URL(result.link).host;
      if (host === 'www.google.com' || host === 'google.com') expect(isGoogleWrapper(result.link)).toBe(true);
    }
  });

  it('next page', async () => {
    const next = page.pagination.next_start;
    expect(next).toBeTruthy();
    const page2 = await client.search('best crm software', { country: 'US', locale: 'en', start: next! });
    expect(page2.organic_success).toBe(true);
    expect(page2.pagination.current).toBe(2);
    const first = new Set(page.organic_results.map((r) => r.link));
    expect(page2.organic_results.some((r) => first.has(r.link))).toBe(false);
  });

  it('several pages in one call', async () => {
    const both = await client.search('python asyncio tutorial', { country: 'US', pages: 2 });
    expect(both.pages).toHaveLength(2);
  });

  it('the same request_id is answered from storage', async () => {
    const request_id = randomUUID();
    const first = await client.search('scrapebeaver sdk', { country: 'US', request_id });
    const again = await client.search('scrapebeaver sdk', { country: 'US', request_id });
    expect(again.search_metadata.id).toBe(first.search_metadata.id);
    expect(again.organic_results.map((r) => r.link)).toEqual(first.organic_results.map((r) => r.link));
  });

  it('search as HTML', async () => {
    const html = await client.searchHtml('weather london', { country: 'GB' });
    expect(html.html.toLowerCase()).toContain('<html');
    expect(html.searchId).toBeTruthy();
  });

  it('resolve answers for a search', async () => {
    const resolved = await client.resolve(page);
    expect(resolved.id).toBe(page.search_metadata.id);
    expect(resolved.status).toBeTruthy();
    const again = await client.resolved(page);
    expect(again.id).toBe(page.search_metadata.id);
    expect(['complete', 'pending', 'not_requested']).toContain(again.status);
  });

  // LLM answers: about 4 credits (one ChatGPT answer, one Gemini task cancelled or answered)

  it('llm engines and limits', async () => {
    const engines = new Set((await client.llm.engines()).map((e) => e.engine));
    expect(engines.has('chatgpt') && engines.has('gemini')).toBe(true);
    const limits = await client.llm.limits();
    expect(limits.bulk_max_items).toBeGreaterThanOrEqual(1);
  });

  it('llm ask returns the answer with sources', { timeout: 320_000 }, async () => {
    const task = await client.llm.ask('chatgpt', 'Name three popular CRM tools for small businesses.', { tag: 'sdk-live' });
    expect(task.status, JSON.stringify([task.outcome, task.error])).toBe('completed');
    expect(task.answer?.text).toBeTruthy();
    expect(task.credits_charged).toBeGreaterThan(0);
    expect((await client.llm.get(task)).id).toBe(task.id);
    const found = await client.llm.tasks({ tag: 'sdk-live', limit: 5 });
    expect(found.tasks.some((t) => t.id === task.id)).toBe(true);
  });

  it('llm create then cancel charges nothing', async () => {
    const idempotencyKey = randomUUID();
    const task = await client.llm.create('gemini', 'What is the capital of France?', { idempotencyKey });
    const same = await client.llm.create('gemini', 'What is the capital of France?', { idempotencyKey });
    expect(same.id).toBe(task.id);
    try {
      const cancelled = await client.llm.cancel(task);
      expect([cancelled.status, cancelled.credits_charged]).toEqual(['cancelled', 0]);
    } catch (e) {
      expect(e).toBeInstanceOf(ConflictError); // it finished first
    }
  });

  it('llm unknown engine is an invalid request', async () => {
    const e = await client.llm.create('no-such-engine', 'hi').catch((x) => x);
    expect(e).toBeInstanceOf(InvalidRequestError);
    expect(e.code).toBeTruthy();
  });

  it('llm usage', async () => {
    expect(await client.llm.usage({ since: '7d' })).toBeTruthy();
    const page = await client.llm.usageExport({ since: '7d', limit: 2 });
    expect(page.tasks.length).toBeLessThanOrEqual(2);
  });

  // Account: free

  it('account balance and ledger', async () => {
    const balance = await client.account.balance();
    expect(balance.available).toBeGreaterThanOrEqual(0);
    const ledger = await client.account.ledger({ limit: 3 });
    expect(ledger.lines.length).toBeLessThanOrEqual(3);
  });

  it('news', async () => {
    const news = await client.news('electric cars', { country: 'US', time_range: 'week' });
    expect(news.news_results.length).toBeGreaterThan(0);
    expect(news.news_results.every((a) => isWebAddress(a.link))).toBe(true);
  });

  it('images', async () => {
    const images = await client.images('red panda', { country: 'US' });
    expect(images.image_results.length).toBeGreaterThan(10);
  });

  it('videos', async () => {
    const videos = await client.videos('how to make sourdough', { country: 'US' });
    expect(videos.video_results.length).toBeGreaterThan(0);
    expect(videos.video_results.every((v) => isWebAddress(v.link))).toBe(true);
  });

  it('AI Overview endpoint', async () => {
    const answer = await client.aiOverview('how do heat pumps work', { country: 'US' });
    expect(answer.search_metadata.id).toBeTruthy();
    if (answer.ai_overview) expect(answer.ai_overview.text).toBeTruthy();
  });

  it('a wrong key is an authentication error', async () => {
    const bad = new ScrapeBeaver({ apiKey: 'psk_not_a_real_key' });
    const error = await bad.limits().catch((e: unknown) => e);
    expect(error).toBeInstanceOf(AuthenticationError);
    expect((error as AuthenticationError).status).toBe(401);
  });

  it('an invalid request is rejected with its reasons', async () => {
    const error = await client.search('coffee', { num: 10_000 }).catch((e: unknown) => e);
    expect(error).toBeInstanceOf(InvalidRequestError);
    expect((error as InvalidRequestError).status).toBe(422);
  });

  it('a timeout is an APITimeoutError', async () => {
    const slow = new ScrapeBeaver({ timeout: 1, maxRetries: 0 });
    await expect(slow.limits()).rejects.toBeInstanceOf(APITimeoutError);
  });

  it('an unreachable host is a connection error', async () => {
    const nowhere = new ScrapeBeaver({ baseURL: 'https://127.0.0.1:9', maxRetries: 1 });
    await expect(nowhere.limits()).rejects.toBeInstanceOf(APIConnectionError);
  });

  it('calls run at once', async () => {
    const [a, b] = await Promise.all([
      client.news('technology', { country: 'US' }),
      client.news('science', { country: 'US' }),
    ]);
    expect(a.news_results.length).toBeGreaterThan(0);
    expect(b.news_results.length).toBeGreaterThan(0);
  });
});
