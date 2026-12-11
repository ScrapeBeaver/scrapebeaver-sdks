package scrapebeaver

import (
	"context"
	"encoding/json"
	"errors"
	"io"
	"net/http"
	"net/http/httptest"
	"strings"
	"sync"
	"testing"
	"time"
)

const page = `{
  "search_metadata": {"id": "s-1", "status": "Success", "verdict": "ok", "total_time_taken": 1.2},
  "search_parameters": {"engine": "google", "q": "coffee"},
  "search_information": {"total_results": 100},
  "organic_results": [{"position": 1, "title": "Coffee", "link": "https://example.com/"}],
  "organic_success": true,
  "pagination": {"current": 1, "next_start": 10}
}`

type answer struct {
	status  int
	body    string
	headers map[string]string
	drop    bool // close the connection without answering
}

type sent struct {
	path   string
	query  string
	header http.Header
	body   map[string]any
}

type fakeAPI struct {
	mu      sync.Mutex
	answers []answer
	sent    []sent
	waits   []time.Duration
}

func newFake(t *testing.T, answers ...answer) (*fakeAPI, *Client) {
	t.Helper()
	f := &fakeAPI{answers: answers}
	srv := httptest.NewServer(http.HandlerFunc(func(w http.ResponseWriter, r *http.Request) {
		f.mu.Lock()
		raw, _ := io.ReadAll(r.Body)
		var body map[string]any
		_ = json.Unmarshal(raw, &body)
		f.sent = append(f.sent, sent{r.URL.Path, r.URL.RawQuery, r.Header.Clone(), body})
		a := f.answers[0]
		if len(f.answers) > 1 {
			f.answers = f.answers[1:]
		}
		f.mu.Unlock()
		if a.drop {
			conn, _, _ := w.(http.Hijacker).Hijack()
			conn.Close()
			return
		}
		for k, v := range a.headers {
			w.Header().Set(k, v)
		}
		w.WriteHeader(a.status)
		_, _ = w.Write([]byte(a.body))
	}))
	t.Cleanup(srv.Close)
	t.Setenv("SCRAPEBEAVER_API_KEY", "")
	t.Setenv("SCRAPEBEAVER_KEY", "")
	t.Setenv("SCRAPEBEAVER_BASE_URL", "")
	c, err := NewClient(WithAPIKey("test-key"), WithBaseURL(srv.URL))
	if err != nil {
		t.Fatal(err)
	}
	c.sleep = func(_ context.Context, d time.Duration) error {
		f.waits = append(f.waits, d)
		return nil
	}
	return f, c
}

func ok(body string) answer { return answer{status: 200, body: body} }

var ctx = context.Background()

func TestSearchSendsTheAPINamesAndReturnsTheTypedPage(t *testing.T) {
	f, c := newFake(t, ok(page))
	res, err := c.Search(ctx, SearchParams{Query: "coffee", Country: "GB", TimeRange: "week", Pages: 2})
	if err != nil {
		t.Fatal(err)
	}
	if !res.OrganicSuccess || res.OrganicResults[0].Link != "https://example.com/" || res.Pagination.NextStart != 10 {
		t.Fatalf("page: %+v", res)
	}
	b := f.sent[0].body
	id, _ := b["request_id"].(string)
	delete(b, "request_id")
	want := map[string]any{"query": "coffee", "country": "GB", "time_range": "week", "pages": float64(2)}
	if !equalJSON(b, want) || len(id) != 36 {
		t.Fatalf("body %v, request_id %q", b, id)
	}
	h := f.sent[0].header
	if h.Get("X-API-Key") != "test-key" || h.Get("User-Agent") != "scrapebeaver-go/"+Version {
		t.Fatalf("headers %v", h)
	}
	if f.sent[0].path != "/v1/search/light" {
		t.Fatal(f.sent[0].path)
	}
}

func TestQueryOrURL(t *testing.T) {
	_, c := newFake(t, ok(page))
	if _, err := c.Search(ctx, SearchParams{}); !errors.Is(err, ErrInvalidRequest) {
		t.Fatal(err)
	}
	if _, err := c.Search(ctx, SearchParams{Query: "a", URL: "b"}); !errors.Is(err, ErrInvalidRequest) {
		t.Fatal(err)
	}
}

func TestExtraBodyAndOwnRequestID(t *testing.T) {
	f, c := newFake(t, ok(page))
	_, err := c.Search(ctx, SearchParams{Query: "coffee", RequestID: "mine"},
		WithExtraBody(map[string]any{"google_domain": "google.co.uk"}))
	if err != nil {
		t.Fatal(err)
	}
	want := map[string]any{"query": "coffee", "request_id": "mine", "google_domain": "google.co.uk"}
	if !equalJSON(f.sent[0].body, want) {
		t.Fatal(f.sent[0].body)
	}
}

func TestSearchHTML(t *testing.T) {
	f, c := newFake(t, answer{status: 200, body: "<html>coffee</html>", headers: map[string]string{"X-Search-Id": "s-9", "X-Verdict": "ok"}})
	p, err := c.SearchHTML(ctx, SearchParams{Query: "coffee"})
	if err != nil {
		t.Fatal(err)
	}
	if *p != (HTMLPage{HTML: "<html>coffee</html>", SearchID: "s-9", Verdict: "ok"}) || f.sent[0].body["format"] != "html" {
		t.Fatalf("%+v %v", p, f.sent[0].body)
	}
}

func Test503WithRetryAfterIsRetriedWithTheSameRequestID(t *testing.T) {
	f, c := newFake(t,
		answer{status: 503, body: `{"detail":"busy"}`, headers: map[string]string{"Retry-After": "2"}},
		ok(page))
	if _, err := c.Search(ctx, SearchParams{Query: "coffee"}); err != nil {
		t.Fatal(err)
	}
	if len(f.sent) != 2 || f.sent[0].body["request_id"] == nil || f.sent[0].body["request_id"] != f.sent[1].body["request_id"] {
		t.Fatal("not retried with the same request_id")
	}
	if len(f.waits) != 1 || f.waits[0] != 2*time.Second {
		t.Fatal(f.waits)
	}
}

func Test503WithoutRetryAfterIsFinal(t *testing.T) {
	_, c := newFake(t, answer{status: 503, body: `{"detail":"no ready profile"}`})
	_, err := c.Search(ctx, SearchParams{Query: "coffee"})
	var e *APIError
	if !errors.Is(err, ErrServiceUnavailable) || !errors.As(err, &e) || e.RetryAfter != 0 || e.Detail != "no ready profile" {
		t.Fatal(err)
	}
}

func TestRateLimitIsWaitedOut(t *testing.T) {
	f, c := newFake(t,
		answer{status: 429, body: `{"detail":"x","limit":"rate","allowed":60,"retry_after":7}`},
		ok(page))
	if _, err := c.Search(ctx, SearchParams{Query: "coffee"}); err != nil {
		t.Fatal(err)
	}
	if len(f.waits) != 1 || f.waits[0] != 7*time.Second {
		t.Fatal(f.waits)
	}
}

func TestMonthlyLimitIsRaisedAtOnce(t *testing.T) {
	f, c := newFake(t, answer{status: 429, body: `{"detail":"used","limit":"monthly","allowed":100,"retry_after":99999}`})
	_, err := c.Search(ctx, SearchParams{Query: "coffee"})
	var e *APIError
	if !errors.Is(err, ErrRateLimited) || !errors.As(err, &e) || e.Limit != "monthly" || e.Allowed != 100 || len(f.sent) != 1 {
		t.Fatal(err)
	}
}

func Test402(t *testing.T) {
	_, c := newFake(t, answer{status: 402, body: `{"detail":"credits used","limit":"credits","balance":0}`})
	_, err := c.Search(ctx, SearchParams{Query: "coffee"})
	var e *APIError
	if !errors.Is(err, ErrInsufficientCredits) || !errors.As(err, &e) || e.RequestID == "" {
		t.Fatal(err)
	}
}

func Test502ReturnsTheTypedAnswerAndIsNotRetried(t *testing.T) {
	f, c := newFake(t, answer{status: 502, body: `{"search_metadata":{"id":"n-1","status":"Error","verdict":"captcha","total_time_taken":3},"search_parameters":{"q":"coffee"},"news_results":[],"pagination":{"current":1}}`})
	res, err := c.News(ctx, NewsParams{Query: "coffee"})
	var e *APIError
	if !errors.Is(err, ErrSearchFailed) || !errors.As(err, &e) || e.Verdict != "captcha" || len(f.sent) != 1 {
		t.Fatal(err)
	}
	if res.SearchMetadata.Verdict != "captcha" {
		t.Fatalf("%+v", res)
	}
	if !strings.Contains(err.Error(), "not billed") {
		t.Fatal(err)
	}
}

func Test422ListsWhatIsWrong(t *testing.T) {
	_, c := newFake(t, answer{status: 422, body: `{"detail":[{"loc":["body","start"],"msg":"Input should be a multiple of 10"}]}`})
	_, err := c.Search(ctx, SearchParams{Query: "coffee", Start: 5})
	if !errors.Is(err, ErrInvalidRequest) || err.Error() != "scrapebeaver: 422 invalid request: start: Input should be a multiple of 10" {
		t.Fatal(err)
	}
}

func Test401(t *testing.T) {
	_, c := newFake(t, answer{status: 401, body: `{"detail":"Invalid API key"}`})
	if _, err := c.Limits(ctx); !errors.Is(err, ErrAuthentication) {
		t.Fatal(err)
	}
}

func Test409OnAFirstAttemptIsReturned(t *testing.T) {
	_, c := newFake(t, answer{status: 409, body: `{"detail":"used for another search"}`})
	if _, err := c.Search(ctx, SearchParams{Query: "coffee", RequestID: "reused"}); !errors.Is(err, ErrConflict) {
		t.Fatal(err)
	}
}

func TestConnectionErrorsAreRetriedAndA409AfterOneMeansStillRunning(t *testing.T) {
	f, c := newFake(t, answer{drop: true}, answer{status: 409, body: `{"detail":"still running"}`}, ok(page))
	if _, err := c.Search(ctx, SearchParams{Query: "coffee"}); err != nil {
		t.Fatal(err)
	}
	if len(f.sent) != 3 || len(f.waits) != 2 {
		t.Fatal(len(f.sent), f.waits)
	}
}

func TestRetriesStopAtMaxRetries(t *testing.T) {
	f, c := newFake(t, answer{drop: true})
	c.maxRetries = 1
	if _, err := c.Search(ctx, SearchParams{Query: "coffee"}); !errors.Is(err, ErrConnection) {
		t.Fatal(err)
	}
	if len(f.sent) != 2 {
		t.Fatal(len(f.sent))
	}
}

func TestResolveWaitingReadsItAgainAfterRetryAfter(t *testing.T) {
	f, c := newFake(t,
		answer{status: 202, body: `{"id":"s-1","status":"pending","retry_after":40,"links":[]}`},
		ok(`{"id":"s-1","status":"pending","retry_after":15,"links":[]}`),
		ok(`{"id":"s-1","status":"complete","retry_after":null,"links":[{"position":4,"link":"https://www.google.com/goto?url=x","url":"https://example.com"}]}`))
	res, err := c.Resolve(ctx, ResolveParams{ID: "s-1", Wait: true})
	if err != nil || res.Status != "complete" || res.Links[0].URL != "https://example.com" {
		t.Fatal(err, res)
	}
	if !equalJSON(f.sent[0].body, map[string]any{"id": "s-1"}) {
		t.Fatal(f.sent[0].body)
	}
	if len(f.sent) != 3 || f.sent[1].path != "/v1/resolve/s-1" || !equalJSON(f.waits, []time.Duration{40 * time.Second, 15 * time.Second}) {
		t.Fatal(len(f.sent), f.sent[1].path, f.waits)
	}
}

func TestResolveWithoutWaitingAnswersAtOnce(t *testing.T) {
	f, c := newFake(t, answer{status: 202, body: `{"id":"s-1","status":"pending","retry_after":40,"links":[]}`})
	res, err := c.Resolve(ctx, ResolveParams{ID: "s-1"})
	if err != nil || res.Status != "pending" || len(f.sent) != 1 {
		t.Fatal(err, res, len(f.sent))
	}
}

func TestIterUsageFollowsTheCursor(t *testing.T) {
	row := `{"request_id":"r","query":"q"}`
	f, c := newFake(t,
		ok(`{"period":{},"searches":[`+row+`,`+row+`],"next_cursor":"c2"}`),
		ok(`{"period":{},"searches":[`+row+`],"next_cursor":null}`))
	n := 0
	for _, err := range c.IterUsage(ctx, UsageParams{Since: "6h"}) {
		if err != nil {
			t.Fatal(err)
		}
		n++
	}
	if n != 3 || !strings.Contains(f.sent[1].query, "cursor=c2") || !strings.Contains(f.sent[0].query, "since=6h") {
		t.Fatal(n, f.sent[0].query, f.sent[1].query)
	}
}

func TestNoKeyFailsAtOnce(t *testing.T) {
	t.Setenv("SCRAPEBEAVER_API_KEY", "")
	t.Setenv("SCRAPEBEAVER_KEY", "")
	_, err := NewClient()
	if !errors.Is(err, ErrAuthentication) || !strings.Contains(err.Error(), "SCRAPEBEAVER_API_KEY") {
		t.Fatal(err)
	}
}

func TestKeyAndBaseURLFromTheEnvironment(t *testing.T) {
	t.Setenv("SCRAPEBEAVER_API_KEY", "")
	t.Setenv("SCRAPEBEAVER_KEY", "from-env")
	t.Setenv("SCRAPEBEAVER_BASE_URL", "https://dev.example.com/")
	c, err := NewClient()
	if err != nil || c.apiKey != "from-env" || c.baseURL != "https://dev.example.com" {
		t.Fatal(err, c)
	}
}

func equalJSON(a, b any) bool {
	x, _ := json.Marshal(a)
	y, _ := json.Marshal(b)
	return string(x) == string(y)
}

const task = `{"id":"t-1","engine":"chatgpt","country":"us","prompt":"best crm","status":"queued","sources":[],"credits_charged":0}`
const done = `{"id":"t-1","engine":"chatgpt","status":"completed","outcome":"answer",
  "answer":{"markdown":"**HubSpot**","text":"HubSpot","model":"gpt","web_search":true},
  "sources":[{"position":1,"url":"https://example.com","title":"CRM","domain":"example.com","cited":true}],"credits_charged":2}`

func TestLLMAskCreatesWithAWaitAndReadsUntilItFinishes(t *testing.T) {
	f, c := newFake(t, answer{status: 202, body: task}, ok(strings.Replace(task, "queued", "running", 1)), ok(done))
	got, err := c.LLM.Ask(ctx, "chatgpt", "best crm", LLMAskParams{Tag: "crm"})
	if err != nil || got.Status != "completed" || got.Answer.Text != "HubSpot" || !got.Sources[0].Cited {
		t.Fatal(err, got)
	}
	if f.sent[0].path != "/v1/llm/chatgpt/tasks" ||
		!equalJSON(f.sent[0].body, map[string]any{"prompt": "best crm", "tag": "crm", "wait_seconds": 90}) ||
		len(f.sent[0].header.Get("Idempotency-Key")) != 36 {
		t.Fatal(f.sent[0])
	}
	if len(f.sent) != 3 || f.sent[1].path != "/v1/llm/tasks/t-1" || f.sent[1].query != "wait_seconds=30" {
		t.Fatal(len(f.sent), f.sent[1].path, f.sent[1].query)
	}
}

func TestLLMCreateRetriesWithTheSameIdempotencyKey(t *testing.T) {
	f, c := newFake(t,
		answer{drop: true},
		answer{status: 409, body: `{"error":{"code":"idempotency_in_progress","message":"still running","retryable":true}}`},
		answer{status: 202, body: task})
	if _, err := c.LLM.Create(ctx, "gemini", "best crm", LLMTaskParams{}); err != nil {
		t.Fatal(err)
	}
	keys := map[string]bool{}
	for _, s := range f.sent {
		keys[s.header.Get("Idempotency-Key")] = true
	}
	if len(f.sent) != 3 || len(keys) != 1 {
		t.Fatal(len(f.sent), keys)
	}
}

func TestLLMErrorsInTheirOwnFormat(t *testing.T) {
	_, c := newFake(t, answer{status: 402, body: `{"error":{"code":"insufficient_credits","message":"Not enough credits","retryable":false,"request_id":"req-9"}}`})
	_, err := c.LLM.Create(ctx, "chatgpt", "x", LLMTaskParams{IdempotencyKey: "k"})
	var e *APIError
	if !errors.Is(err, ErrInsufficientCredits) || !errors.As(err, &e) || e.Code != "insufficient_credits" ||
		e.Detail != "Not enough credits" || e.RequestID != "k" {
		t.Fatal(err)
	}
}

func TestLLMRateLimitIsWaitedOut(t *testing.T) {
	f, c := newFake(t,
		answer{status: 429, headers: map[string]string{"Retry-After": "3"}, body: `{"error":{"code":"rate_limited","message":"slow down","retryable":true}}`},
		ok(`{"bulk_max_items":500}`))
	got, err := c.LLM.Limits(ctx)
	if err != nil || got.BulkMaxItems != 500 || !equalJSON(f.waits, []time.Duration{3 * time.Second}) {
		t.Fatal(err, got, f.waits)
	}
}

func TestLLMBulkGivesEveryPromptItsOwnKey(t *testing.T) {
	f, c := newFake(t, answer{status: 202, body: `{"tasks":[` + task + `,` + task + `]}`})
	tasks, err := c.LLM.Bulk(ctx, "meta_ai", []LlmBulkItem{{Prompt: "a"}, {Prompt: "b", Tag: "t", IdempotencyKey: "mine"}}, 0)
	items := f.sent[0].body["items"].([]any)
	first, second := items[0].(map[string]any), items[1].(map[string]any)
	if err != nil || len(tasks) != 2 || len(first["idempotency_key"].(string)) != 36 ||
		!equalJSON(second, map[string]any{"prompt": "b", "tag": "t", "idempotency_key": "mine"}) {
		t.Fatal(err, tasks, items)
	}
}

func TestLLMTasksCancelEnginesAndExport(t *testing.T) {
	f, c := newFake(t,
		ok(`{"tasks":[`+task+`],"next_cursor":"c2"}`),
		ok(`{"tasks":[`+done+`],"next_cursor":null}`),
		ok(strings.Replace(task, "queued", "cancelled", 1)),
		ok(`{"engines":[{"engine":"chatgpt","price_credits":2}]}`),
		ok(`{"period":{},"tasks":[],"next_cursor":null}`))
	var statuses []string
	for row, err := range c.LLM.IterTasks(ctx, LLMTasksParams{Tag: "crm"}) {
		if err != nil {
			t.Fatal(err)
		}
		statuses = append(statuses, row.Status)
	}
	if !equalJSON(statuses, []string{"queued", "completed"}) || !strings.Contains(f.sent[1].query, "cursor=c2") {
		t.Fatal(statuses, f.sent[1].query)
	}
	if got, err := c.LLM.Cancel(ctx, "t-1"); err != nil || got.Status != "cancelled" || f.sent[2].path != "/v1/llm/tasks/t-1/cancel" {
		t.Fatal(err, got)
	}
	if engines, err := c.LLM.Engines(ctx); err != nil || engines[0].PriceCredits != 2 {
		t.Fatal(err, engines)
	}
	if _, err := c.LLM.UsageExport(ctx, LLMUsageParams{Since: "7d", Status: []string{"completed", "failed"}}); err != nil ||
		!strings.Contains(f.sent[4].query, "status=completed&status=failed") {
		t.Fatal(err, f.sent[4].query)
	}
}

func TestAccountBalanceAndLedger(t *testing.T) {
	f, c := newFake(t, ok(`{"available":98852}`), ok(`{"lines":[{"id":"l-1","kind":"capture","product":"llm"}],"next_cursor":null}`))
	if b, err := c.Account.Balance(ctx); err != nil || b.Available != 98852 {
		t.Fatal(err, b)
	}
	var products []string
	for line, err := range c.Account.IterLedger(ctx, LedgerParams{Product: "llm"}) {
		if err != nil {
			t.Fatal(err)
		}
		products = append(products, line.Product)
	}
	if !equalJSON(products, []string{"llm"}) || f.sent[1].path != "/v1/account/ledger" || f.sent[1].query != "product=llm" {
		t.Fatal(products, f.sent[1])
	}
}
