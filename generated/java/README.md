# ScrapeBeaver for Java

Java client for the [ScrapeBeaver API](https://scrapebeaver.com/docs): Google Search, News, Images, Videos and
AI Overview results as JSON, answers of ChatGPT, Gemini and Meta AI with their sources, and your credits.
Generated from the API's OpenAPI spec. Java 11+.

```xml
<dependency>
  <groupId>com.scrapebeaver</groupId>
  <artifactId>scrapebeaver</artifactId>
  <version>0.2.0</version>
</dependency>
```

```java
import com.scrapebeaver.ApiClient;
import com.scrapebeaver.api.AccountApi;
import com.scrapebeaver.api.LlmApi;
import com.scrapebeaver.api.SearchApi;
import com.scrapebeaver.model.*;

ApiClient client = new ApiClient();
String key = System.getenv("SCRAPEBEAVER_API_KEY");
client.setRequestInterceptor(request -> request.header("X-API-Key", key).header("User-Agent", "scrapebeaver-java/0.2.0"));

// Google Search (1 credit)
LightSearchResponse page = new SearchApi(client).search(new LightSearchRequest().query("best crm software").country("US"));
page.getOrganicResults().forEach(r -> System.out.println(r.getPosition() + ". " + r.getTitle() + " " + r.getLink()));

// An LLM answer (2 credits, only for an answer): wait up to 30 s, then read the task again
LlmApi llm = new LlmApi(client);
LlmTask task = llm.createLlmTask("chatgpt", new LlmTaskRequest().prompt("Best CRM for a small team?").waitSeconds(30), null);
while (task.getStatus().equals("queued") || task.getStatus().equals("running")) {
    task = llm.getLlmTask(task.getId(), 30);
}
System.out.println(task.getAnswer() != null ? task.getAnswer().getMarkdown() : task.getOutcome());

// Credits
System.out.println(new AccountApi(client).getBalance().getAvailable());
```

An error answer throws `com.scrapebeaver.ApiException` with `getCode()` (the HTTP status) and `getResponseBody()`.

| Class | Methods |
|---|---|
| `SearchApi` | `search`, `searchNews`, `searchImages`, `searchVideos`, `searchAiOverview`, `resolveLinks`, `getResolvedLinks`, `getSearchUsage`, `exportSearchUsage`, `getSearchLimits` |
| `LlmApi` | `createLlmTask`, `createLlmTasks`, `getLlmTask`, `cancelLlmTask`, `listLlmTasks`, `listLlmEngines`, `getLlmUsage`, `exportLlmUsage`, `getLlmLimits` |
| `AccountApi` | `getBalance`, `getLedger` |

Every model: [docs/](docs) (its auth examples come from the generator: use the interceptor above).
API reference: https://scrapebeaver.com/docs. License: MIT.
