# ScrapeBeaver for PHP

PHP client for the [ScrapeBeaver API](https://scrapebeaver.com/docs): Google Search, News, Images, Videos and
AI Overview results as JSON, answers of ChatGPT, Gemini and Meta AI with their sources, and your credits.
Generated from the API's OpenAPI spec. PHP 8.1+.

```bash
composer require scrapebeaver/scrapebeaver
```

```php
<?php
require 'vendor/autoload.php';

use ScrapeBeaver\Configuration;
use ScrapeBeaver\Api\{AccountApi, LLMApi, SearchApi};
use ScrapeBeaver\Model\{LightSearchRequest, LlmTaskRequest};

$config = Configuration::getDefaultConfiguration()->setApiKey('X-API-Key', getenv('SCRAPEBEAVER_API_KEY'));
$http = new GuzzleHttp\Client();

// Google Search (1 credit)
$page = (new SearchApi($http, $config))->search(new LightSearchRequest(['query' => 'best crm software', 'country' => 'US']));
foreach ($page->getOrganicResults() as $r) {
    echo $r->getPosition(), '. ', $r->getTitle(), ' ', $r->getLink(), "\n";
}

// An LLM answer (2 credits, only for an answer): wait up to 30 s, then read the task again
$llm = new LLMApi($http, $config);
$task = $llm->createLlmTask('chatgpt', new LlmTaskRequest(['prompt' => 'Best CRM for a small team?', 'wait_seconds' => 30]));
while (in_array($task->getStatus(), ['queued', 'running'], true)) {
    $task = $llm->getLlmTask($task->getId(), 30);
}
echo $task->getAnswer()?->getMarkdown(), "\n";

// Credits
echo (new AccountApi($http, $config))->getBalance()->getAvailable(), "\n";
```

An error answer throws `ScrapeBeaver\ApiException` with `getCode()` (the HTTP status) and `getResponseBody()`.

| Class | Methods |
|---|---|
| `SearchApi` | `search`, `searchNews`, `searchImages`, `searchVideos`, `searchAiOverview`, `resolveLinks`, `getResolvedLinks`, `getSearchUsage`, `exportSearchUsage`, `getSearchLimits` |
| `LLMApi` | `createLlmTask`, `createLlmTasks`, `getLlmTask`, `cancelLlmTask`, `listLlmTasks`, `listLlmEngines`, `getLlmUsage`, `exportLlmUsage`, `getLlmLimits` |
| `AccountApi` | `getBalance`, `getLedger` |

Every method and model: [docs/](docs). API reference: https://scrapebeaver.com/docs. License: MIT.
