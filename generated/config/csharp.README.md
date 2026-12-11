# ScrapeBeaver for .NET

.NET client for the [ScrapeBeaver API](https://scrapebeaver.com/docs): Google Search, News, Images, Videos and
AI Overview results as JSON, answers of ChatGPT, Gemini and Meta AI with their sources, and your credits.
Generated from the API's OpenAPI spec. .NET 8+.

```bash
dotnet add package ScrapeBeaver
```

```csharp
using Microsoft.Extensions.DependencyInjection;
using Microsoft.Extensions.Hosting;
using ScrapeBeaver.Api;
using ScrapeBeaver.Client;
using ScrapeBeaver.Extensions;
using ScrapeBeaver.Model;

var key = Environment.GetEnvironmentVariable("SCRAPEBEAVER_API_KEY")!;
var host = Host.CreateDefaultBuilder()
    .ConfigureApi((context, services, options) =>
    {
        options.AddTokens(new ApiKeyToken(key, ClientUtils.ApiKeyHeader.X_API_Key));
        options.AddApiHttpClients(http => http.BaseAddress = new Uri("https://api.scrapebeaver.com"));
    })
    .Build();

// Google Search (1 credit)
var search = host.Services.GetRequiredService<ISearchApi>();
var page = (await search.SearchAsync(new LightSearchRequest(query: new("best crm software"), country: new("US")))).Ok()!;
foreach (var r in page.OrganicResults) Console.WriteLine($"{r.Position}. {r.Title} {r.Link}");

// An LLM answer (2 credits, only for an answer): wait up to 30 s, then read the task again
var llm = host.Services.GetRequiredService<ILLMApi>();
var created = await llm.CreateLlmTaskAsync("chatgpt", new LlmTaskRequest("Best CRM for a small team?", waitSeconds: new Option<int?>(30)));
var task = (created.Ok() ?? created.Accepted())!;  // 200 when already done, 202 while it runs
while (task.Status is "queued" or "running")
    task = (await llm.GetLlmTaskAsync(task.Id, new Option<int>(30))).Ok()!;
Console.WriteLine(task.Answer?.Markdown);

// Credits
var balance = (await host.Services.GetRequiredService<IAccountApi>().GetBalanceAsync()).Ok()!;
Console.WriteLine(balance.Available);
```

A call does not throw on an error answer: check `IsOk` or `StatusCode` on the response (`IsUnauthorized` for a
wrong key); `Ok()` is null then, and `RawContent` holds the API's error body. Creating an LLM task answers
`200` when the task is already done and `202 Accepted` while it runs.

| Interface | Methods (`…Async`) |
|---|---|
| `ISearchApi` | `Search`, `SearchNews`, `SearchImages`, `SearchVideos`, `SearchAiOverview`, `ResolveLinks`, `GetResolvedLinks`, `GetSearchUsage`, `ExportSearchUsage`, `GetSearchLimits` |
| `ILLMApi` | `CreateLlmTask`, `CreateLlmTasks`, `GetLlmTask`, `CancelLlmTask`, `ListLlmTasks`, `ListLlmEngines`, `GetLlmUsage`, `ExportLlmUsage`, `GetLlmLimits` |
| `IAccountApi` | `GetBalance`, `GetLedger` |

Every model: [docs/](docs). API reference: https://scrapebeaver.com/docs. License: MIT.
