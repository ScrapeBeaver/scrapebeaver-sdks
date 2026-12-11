package scrapebeaver

import (
	"context"
	"fmt"
	"iter"
	"net/http"
	"net/url"
	"strconv"
	"time"
)

// LLMClient asks ChatGPT, Gemini and Meta AI: Client.LLM.
//
// A task is one prompt asked of one engine. Only an answer is charged (PriceCredits of Engines);
// a task that fails, expires or is cancelled costs nothing.
//
//	task, err := client.LLM.Ask(ctx, "chatgpt", "Best CRM for a 10-person sales team?", scrapebeaver.LLMAskParams{})
//	fmt.Println(task.Answer.Markdown, task.Sources)
type LLMClient struct{ c *Client }

// LLMTaskParams are what Create takes besides the engine and the prompt.
type LLMTaskParams struct {
	// Tag is your label, to find the task again with Tasks.
	Tag string
	// WaitSeconds holds the call up to this long (at most 90) for the task to finish.
	WaitSeconds int
	// DeadlineSeconds is how long the task may wait for an engine before it expires, 60 to 86 400.
	DeadlineSeconds int
	// IdempotencyKey is yours, or a new one: a retry with the same key never creates or charges a task twice.
	IdempotencyKey string
}

// LLMAskParams are what Ask takes besides the engine and the prompt.
type LLMAskParams struct {
	Tag            string
	IdempotencyKey string
	// Timeout is how long to wait for the answer. Default 5 minutes.
	Timeout time.Duration
}

// LLMTasksParams filter and page Tasks.
type LLMTasksParams struct {
	Engine string
	// Status is queued, running, completed, failed, expired or cancelled.
	Status string
	Tag    string
	Since  time.Time
	Cursor string
	// Limit is tasks per page, 1 to 500. Default 100.
	Limit int
}

// LLMUsageParams are the period of Usage and UsageExport, and the paging of UsageExport.
type LLMUsageParams struct {
	// Since is how far back from now: "90m", "24h", "7d"; 31 days at most. Default "24h".
	Since string
	From  time.Time
	To    time.Time
	// Status keeps only these statuses in UsageExport; "in_progress" is queued and running.
	Status []string
	Cursor string
	// Limit is tasks per page of UsageExport, 1 to 1000. Default 200.
	Limit int
	Order string
}

var unfinished = map[string]bool{"queued": true, "running": true}

func enginePath(engine string) (string, error) {
	if engine == "" {
		return "", fmt.Errorf("%w: pass an engine, e.g. \"chatgpt\"; Client.LLM.Engines lists them", ErrInvalidRequest)
	}
	return "/v1/llm/" + url.PathEscape(engine), nil
}

// Ask asks and waits for the answer: the task once it has finished, or as it is after the timeout.
// Check Status: "completed" has Answer and Sources; "failed" and "expired" have Outcome and Error.
func (l *LLMClient) Ask(ctx context.Context, engine, prompt string, p LLMAskParams, opts ...CallOption) (*LlmTask, error) {
	timeout := p.Timeout
	if timeout <= 0 {
		timeout = llmAskTimeout
	}
	deadline := time.Now().Add(timeout)
	task, err := l.Create(ctx, engine, prompt, LLMTaskParams{
		Tag: p.Tag, IdempotencyKey: p.IdempotencyKey, WaitSeconds: min(llmCreateWaitMax, int(timeout.Seconds())),
	}, opts...)
	for err == nil && unfinished[task.Status] {
		left := int(time.Until(deadline).Seconds())
		if left < 1 {
			break
		}
		task, err = l.Get(ctx, task.ID, min(llmGetWaitMax, left))
	}
	return task, err
}

// Create creates a task and returns it at once, or after up to WaitSeconds (at most 90) if it
// finishes by then. Read it later with Get. An Idempotency-Key is always sent, so a retry never
// creates or charges a task twice.
func (l *LLMClient) Create(ctx context.Context, engine, prompt string, p LLMTaskParams, opts ...CallOption) (*LlmTask, error) {
	path, err := enginePath(engine)
	if err != nil {
		return nil, err
	}
	cl := l.c.newCall(http.MethodPost, path+"/tasks", opts)
	cl.requestID = requestID(p.IdempotencyKey)
	cl.headers = map[string]string{"Idempotency-Key": cl.requestID}
	if cl.timeout == 0 {
		cl.timeout = time.Duration(p.WaitSeconds)*time.Second + llmTimeoutMargin
	}
	body := LlmTaskRequest{Prompt: prompt, Tag: p.Tag, WaitSeconds: p.WaitSeconds, DeadlineSeconds: p.DeadlineSeconds}
	if err := cl.setBody(body); err != nil {
		return nil, err
	}
	var out LlmTask
	return &out, l.c.run(ctx, cl, &out)
}

// Bulk creates up to 500 tasks for one engine at once, all or none. Items without an
// IdempotencyKey get a new one, so a retry creates and charges nothing twice.
func (l *LLMClient) Bulk(ctx context.Context, engine string, items []LlmBulkItem, deadlineSeconds int, opts ...CallOption) ([]LlmTask, error) {
	path, err := enginePath(engine)
	if err != nil {
		return nil, err
	}
	sent := make([]LlmBulkItem, len(items))
	for i, it := range items {
		it.IdempotencyKey = requestID(it.IdempotencyKey)
		sent[i] = it
	}
	cl := l.c.newCall(http.MethodPost, path+"/tasks/bulk", opts)
	if err := cl.setBody(LlmBulkRequest{Items: sent, DeadlineSeconds: deadlineSeconds}); err != nil {
		return nil, err
	}
	var out LlmBulkResponse
	err = l.c.run(ctx, cl, &out)
	return out.Tasks, err
}

// Get returns a task, finished or not. With waitSeconds (at most 30) the call waits for it to finish.
func (l *LLMClient) Get(ctx context.Context, taskID string, waitSeconds int) (*LlmTask, error) {
	cl := l.c.newCall(http.MethodGet, "/v1/llm/tasks/"+url.PathEscape(taskID), nil)
	if waitSeconds > 0 {
		cl.query = url.Values{"wait_seconds": {strconv.Itoa(waitSeconds)}}
	}
	cl.timeout = time.Duration(waitSeconds)*time.Second + llmTimeoutMargin
	var out LlmTask
	return &out, l.c.run(ctx, cl, &out)
}

// Cancel cancels a task that has not finished; nothing is charged for it.
func (l *LLMClient) Cancel(ctx context.Context, taskID string) (*LlmTask, error) {
	var out LlmTask
	return &out, l.c.run(ctx, l.c.newCall(http.MethodPost, "/v1/llm/tasks/"+url.PathEscape(taskID)+"/cancel", nil), &out)
}

// Tasks returns one page of your tasks, newest first. NextCursor leads to the next page.
func (l *LLMClient) Tasks(ctx context.Context, p LLMTasksParams) (*LlmTaskPage, error) {
	cl := l.c.newCall(http.MethodGet, "/v1/llm/tasks", nil)
	cl.query = url.Values{}
	set(cl.query, "engine", p.Engine)
	set(cl.query, "status", p.Status)
	set(cl.query, "tag", p.Tag)
	set(cl.query, "cursor", p.Cursor)
	if !p.Since.IsZero() {
		cl.query.Set("since", p.Since.UTC().Format(time.RFC3339))
	}
	if p.Limit > 0 {
		cl.query.Set("limit", strconv.Itoa(p.Limit))
	}
	var out LlmTaskPage
	return &out, l.c.run(ctx, cl, &out)
}

// IterTasks yields every task that matches, newest first, following NextCursor.
func (l *LLMClient) IterTasks(ctx context.Context, p LLMTasksParams) iter.Seq2[LlmTask, error] {
	return pages(func(cursor string) ([]LlmTask, string, error) {
		p.Cursor = cursor
		page, err := l.Tasks(ctx, p)
		if err != nil {
			return nil, "", err
		}
		return page.Tasks, page.NextCursor, nil
	})
}

// Engines returns the engines and countries available now, with the price of an answer and how long one takes.
func (l *LLMClient) Engines(ctx context.Context) ([]LlmEngineAvailability, error) {
	var out LlmEngineList
	err := l.c.run(ctx, l.c.newCall(http.MethodGet, "/v1/llm/engines", nil), &out)
	return out.Engines, err
}

// Usage returns your tasks, answers, failures and credits over a period (31 days at most).
func (l *LLMClient) Usage(ctx context.Context, p LLMUsageParams) (*LlmUsageResponse, error) {
	cl := l.c.newCall(http.MethodGet, "/v1/llm/usage", nil)
	cl.query = period(UsageParams{Since: p.Since, From: p.From, To: p.To})
	var out LlmUsageResponse
	return &out, l.c.run(ctx, cl, &out)
}

// UsageExport returns one page of your tasks of a period, one row each. NextCursor leads to the next page.
func (l *LLMClient) UsageExport(ctx context.Context, p LLMUsageParams) (*LlmUsageExport, error) {
	cl := l.c.newCall(http.MethodGet, "/v1/llm/usage/export", nil)
	cl.query = period(UsageParams{Since: p.Since, From: p.From, To: p.To})
	cl.query.Set("format", "json")
	for _, s := range p.Status {
		cl.query.Add("status", s)
	}
	set(cl.query, "cursor", p.Cursor)
	set(cl.query, "order", p.Order)
	if p.Limit > 0 {
		cl.query.Set("limit", strconv.Itoa(p.Limit))
	}
	var out LlmUsageExport
	return &out, l.c.run(ctx, cl, &out)
}

// IterUsage yields every task of the period, following NextCursor.
func (l *LLMClient) IterUsage(ctx context.Context, p LLMUsageParams) iter.Seq2[LlmUsageTask, error] {
	if p.Limit == 0 {
		p.Limit = defaultUsagePageSize
	}
	return pages(func(cursor string) ([]LlmUsageTask, string, error) {
		p.Cursor = cursor
		page, err := l.UsageExport(ctx, p)
		if err != nil {
			return nil, "", err
		}
		return page.Tasks, page.NextCursor, nil
	})
}

// Limits returns your LLM limits (tasks at once, per minute, running in parallel), and what is in use now.
func (l *LLMClient) Limits(ctx context.Context) (*LlmLimitsResponse, error) {
	var out LlmLimitsResponse
	return &out, l.c.run(ctx, l.c.newCall(http.MethodGet, "/v1/llm/limits", nil), &out)
}

// AccountClient is the credits every product spends: Client.Account.
type AccountClient struct{ c *Client }

// LedgerParams filter and page Ledger.
type LedgerParams struct {
	// Product keeps only this product's lines, e.g. "search" or "llm".
	Product string
	Since   time.Time
	Cursor  string
	// Limit is lines per page, 1 to 500. Default 100.
	Limit int
}

// Balance returns the credits you can spend now (Available), what is reserved for work running,
// and the month's allowance.
func (a *AccountClient) Balance(ctx context.Context) (*BalanceResponse, error) {
	var out BalanceResponse
	return &out, a.c.run(ctx, a.c.newCall(http.MethodGet, "/v1/account/balance", nil), &out)
}

// Ledger returns one page of your credit history, newest first: plans bought, credits spent per product.
func (a *AccountClient) Ledger(ctx context.Context, p LedgerParams) (*LedgerResponse, error) {
	cl := a.c.newCall(http.MethodGet, "/v1/account/ledger", nil)
	cl.query = url.Values{}
	set(cl.query, "product", p.Product)
	set(cl.query, "cursor", p.Cursor)
	if !p.Since.IsZero() {
		cl.query.Set("since", p.Since.UTC().Format(time.RFC3339))
	}
	if p.Limit > 0 {
		cl.query.Set("limit", strconv.Itoa(p.Limit))
	}
	var out LedgerResponse
	return &out, a.c.run(ctx, cl, &out)
}

// IterLedger yields every line of your credit history, following NextCursor.
func (a *AccountClient) IterLedger(ctx context.Context, p LedgerParams) iter.Seq2[LedgerLineResponse, error] {
	return pages(func(cursor string) ([]LedgerLineResponse, string, error) {
		p.Cursor = cursor
		page, err := a.Ledger(ctx, p)
		if err != nil {
			return nil, "", err
		}
		return page.Lines, page.NextCursor, nil
	})
}

// pages yields the rows of every page that next returns, until a page has no next cursor.
func pages[T any](next func(cursor string) ([]T, string, error)) iter.Seq2[T, error] {
	return func(yield func(T, error) bool) {
		cursor := ""
		for {
			rows, nextCursor, err := next(cursor)
			if err != nil {
				var zero T
				yield(zero, err)
				return
			}
			for _, row := range rows {
				if !yield(row, nil) {
					return
				}
			}
			if nextCursor == "" {
				return
			}
			cursor = nextCursor
		}
	}
}

func set(q url.Values, key, value string) {
	if value != "" {
		q.Set(key, value)
	}
}
