// Against the real API: every method once, the errors a caller meets, and the retry guarantee.
// Runs only with `npm run test:live` and SCRAPEBEAVER_API_KEY set; spends about 10 credits.
import { randomUUID } from 'node:crypto';
import { beforeAll, describe, expect, it } from 'vitest';
import {
  APIConnectionError,
  APITimeoutError,
  AuthenticationError,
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
    const first = await client.usageExport({ since: '1h', limit: 1 });
    expect(first.searches.length).toBeLessThanOrEqual(1);
    const rows = [];
    for await (const row of client.iterUsage({ since: '1h', limit: 2 })) {
      rows.push(row);
      if (rows.length === 3) break; // crosses a page boundary
    }
    expect(rows).toHaveLength(3);
    expect(rows.every((r) => r.query && r.requested_at)).toBe(true);
  });

  it('search is typed and its links are addresses', () => {
    expect(page.search_metadata.status).toBe('Success');
    expect(page.organic_success).toBe(true);
    for (const result of page.organic_results) {
      expect(result.position).toBeGreaterThanOrEqual(1);
      expect(isWebAddress(result.link)).toBe(true);
      expect(isGoogleWrapper(result.link)).toBe(false);
    }
  });

  // The API returns AI Overview sources as Google /url?...&url=<page> wrappers (search-api only unwraps
  // /goto links). This fails until the API puts the page in `link` and the wrapper in `redirect_link`.
  it.fails('AI Overview sources lead to the cited pages (known API issue)', () => {
    const sources = page.ai_overview?.sources ?? [];
    expect(sources.length).toBeGreaterThan(0);
    expect(sources.filter((s) => isGoogleWrapper(s.link))).toEqual([]);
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
