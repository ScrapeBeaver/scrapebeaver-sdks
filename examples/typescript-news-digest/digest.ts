/**
 * A Markdown digest of the latest Google News for a few topics, on the ScrapeBeaver SDK.
 *
 *   npm install scrapebeaver
 *   export SCRAPEBEAVER_API_KEY=your_api_key
 *   node digest.ts "electric cars" "solar power" > digest.md      # Node 22.18+ runs .ts as is
 */
import { InsufficientCreditsError, ScrapeBeaver, SearchFailedError } from 'scrapebeaver';

const topics = process.argv.slice(2);
if (topics.length === 0) {
  console.error('usage: node digest.ts "topic" ["topic" ...]');
  process.exit(2);
}

const client = new ScrapeBeaver();
const lines: string[] = [`# News digest, ${new Date().toISOString().slice(0, 10)}`, ''];

const answers = await Promise.allSettled(
  topics.map((topic) => client.news(topic, { country: 'US', time_range: 'day' })),
);

answers.forEach((answer, i) => {
  lines.push(`## ${topics[i]}`, '');
  if (answer.status === 'rejected') {
    const error = answer.reason;
    if (error instanceof InsufficientCreditsError) lines.push('_Out of credits._');
    else if (error instanceof SearchFailedError) lines.push(`_Google did not answer (${error.verdict}); not billed._`);
    else lines.push(`_Error: ${String(error)}_`);
  } else if (answer.value.news_results.length === 0) {
    lines.push('_Nothing in the last day._');
  } else {
    for (const article of answer.value.news_results.slice(0, 5)) {
      const source = article.source ? ` (${article.source})` : '';
      lines.push(`- [${article.title}](${article.link})${source}`);
    }
  }
  lines.push('');
});

console.log(lines.join('\n'));
