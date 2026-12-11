// Package scrapebeaver is the official Go client for the ScrapeBeaver API: Google Search, News,
// Images, Videos and AI Overview results as typed JSON, and ChatGPT, Gemini and Meta AI answers
// with their sources (Client.LLM).
//
//	client, err := scrapebeaver.NewClient() // reads SCRAPEBEAVER_API_KEY
//	page, err := client.Search(ctx, scrapebeaver.SearchParams{Query: "coffee shops london", Country: "GB"})
//	for _, r := range page.OrganicResults {
//		fmt.Println(r.Position, r.Title, r.Link)
//	}
package scrapebeaver

import (
	"bytes"
	"context"
	"crypto/rand"
	"encoding/json"
	"errors"
	"fmt"
	"io"
	"iter"
	"math"
	mrand "math/rand/v2"
	"net/http"
	"net/url"
	"os"
	"strconv"
	"strings"
	"time"
)

// Version of this SDK, sent in the User-Agent.
const Version = "0.2.0"

// DefaultBaseURL is the API's address.
const DefaultBaseURL = "https://api.scrapebeaver.com"

const (
	defaultTimeout       = 90 * time.Second
	resolveWaitTimeout   = 200 * time.Second
	resolvePollDefault   = 5 * time.Second
	llmTimeoutMargin     = 30 * time.Second
	llmCreateWaitMax     = 90 // seconds, the longest WaitSeconds of a create
	llmGetWaitMax        = 30 // and of a read
	llmAskTimeout        = 5 * time.Minute
	defaultMaxRetries    = 2
	backoffBase          = 500 * time.Millisecond
	backoffMax           = 8 * time.Second
	unavailableWaitMax   = 30 * time.Second
	limitWaitMax         = 60 * time.Second
	defaultUsagePageSize = 1000
)

// Request parameters keep the API's own fields; see the API reference for each.
type (
	SearchParams     = LightSearchRequest
	NewsParams       = NewsSearchRequest
	ImagesParams     = ImagesSearchRequest
	VideosParams     = VideosSearchRequest
	AIOverviewParams = AIOverviewRequest
	ResolveParams    = ResolveRequest
)

// UsageParams is the period of Usage and UsageExport.
type UsageParams struct {
	// Since is how far back from now, within the last 24 hours: "90m", "6h", "24h". Default "24h".
	Since string
	// From is the start of the period. Instead of Since.
	From time.Time
	// To is the end of the period, not included. Needs From.
	To time.Time
	// Cursor and Limit page UsageExport; Order is "asc" (default) or "desc".
	Cursor string
	Limit  int
	Order  string
}

// HTMLPage is Google's page itself, from the *HTML methods.
type HTMLPage struct {
	HTML     string
	SearchID string
	Verdict  string
}

// Client calls the API. It is safe for concurrent use.
type Client struct {
	// LLM asks ChatGPT, Gemini and Meta AI, and returns their answers with sources.
	LLM *LLMClient
	// Account is the credits every product spends.
	Account *AccountClient

	apiKey     string
	baseURL    string
	timeout    time.Duration
	maxRetries int
	http       *http.Client
	sleep      func(context.Context, time.Duration) error
}

// Option configures a Client.
type Option func(*Client)

// WithAPIKey sets the key. Default: SCRAPEBEAVER_API_KEY.
func WithAPIKey(key string) Option { return func(c *Client) { c.apiKey = key } }

// WithBaseURL sets the API's address. Default: https://api.scrapebeaver.com, or SCRAPEBEAVER_BASE_URL.
func WithBaseURL(u string) Option { return func(c *Client) { c.baseURL = strings.TrimRight(u, "/") } }

// WithTimeout sets the time allowed for one attempt. Default 90 s.
func WithTimeout(d time.Duration) Option { return func(c *Client) { c.timeout = d } }

// WithMaxRetries sets how many times a call is retried. Default 2; 0 turns retries off.
func WithMaxRetries(n int) Option { return func(c *Client) { c.maxRetries = n } }

// WithHTTPClient sets the http.Client to send with (a proxy, a custom transport).
func WithHTTPClient(h *http.Client) Option { return func(c *Client) { c.http = h } }

// NewClient returns a Client. It fails at once when no key is given or set in the environment.
func NewClient(options ...Option) (*Client, error) {
	c := &Client{
		apiKey:     firstEnv("SCRAPEBEAVER_API_KEY", "SCRAPEBEAVER_KEY"),
		baseURL:    strings.TrimRight(orDefault(os.Getenv("SCRAPEBEAVER_BASE_URL"), DefaultBaseURL), "/"),
		timeout:    defaultTimeout,
		maxRetries: defaultMaxRetries,
		http:       http.DefaultClient,
		sleep:      sleepCtx,
	}
	for _, o := range options {
		o(c)
	}
	if c.apiKey == "" {
		return nil, fmt.Errorf("%w: no API key; pass scrapebeaver.WithAPIKey or set SCRAPEBEAVER_API_KEY "+
			"(create a key at https://scrapebeaver.com/account)", ErrAuthentication)
	}
	c.LLM = &LLMClient{c: c}
	c.Account = &AccountClient{c: c}
	return c, nil
}

// CallOption changes one call.
type CallOption func(*call)

// WithExtraBody sends parameters this SDK version does not know yet, as they are.
func WithExtraBody(fields map[string]any) CallOption {
	return func(c *call) { c.extra = fields }
}

// WithCallTimeout overrides the client's timeout for one call.
func WithCallTimeout(d time.Duration) CallOption { return func(c *call) { c.timeout = d } }

// Search returns Google's results for a query (or your own Google results URL). Billed when it
// answers. Check OrganicSuccess first; page 2 is Start: page.Pagination.NextStart.
func (c *Client) Search(ctx context.Context, p SearchParams, opts ...CallOption) (*LightSearchResponse, error) {
	if (p.Query == "") == (p.URL == "") {
		return nil, fmt.Errorf("%w: pass a Query or a URL, not both", ErrInvalidRequest)
	}
	p.Format = jsonFormat(p.Format)
	var out LightSearchResponse
	p.RequestID = requestID(p.RequestID)
	return &out, c.search(ctx, "/v1/search/light", p.RequestID, p, &out, opts)
}

// SearchHTML returns Google's results page itself, as HTML.
func (c *Client) SearchHTML(ctx context.Context, p SearchParams, opts ...CallOption) (*HTMLPage, error) {
	if (p.Query == "") == (p.URL == "") {
		return nil, fmt.Errorf("%w: pass a Query or a URL, not both", ErrInvalidRequest)
	}
	p.Format = "html"
	p.RequestID = requestID(p.RequestID)
	return c.searchHTML(ctx, "/v1/search/light", p.RequestID, p, opts)
}

// AIOverview returns Google's AI Overview for a query, with the pages it cites. AIOverview is
// nil when Google gave none.
func (c *Client) AIOverview(ctx context.Context, p AIOverviewParams, opts ...CallOption) (*AIOverviewSearchResponse, error) {
	var out AIOverviewSearchResponse
	p.RequestID = requestID(p.RequestID)
	return &out, c.search(ctx, "/v1/search/ai-overview", p.RequestID, p, &out, opts)
}

// News returns Google News articles for a query, with publisher and publication time.
func (c *Client) News(ctx context.Context, p NewsParams, opts ...CallOption) (*NewsSearchResponse, error) {
	p.Format = jsonFormat(p.Format)
	var out NewsSearchResponse
	p.RequestID = requestID(p.RequestID)
	return &out, c.search(ctx, "/v1/search/news", p.RequestID, p, &out, opts)
}

// NewsHTML returns Google's News page itself, as HTML.
func (c *Client) NewsHTML(ctx context.Context, p NewsParams, opts ...CallOption) (*HTMLPage, error) {
	p.Format = "html"
	p.RequestID = requestID(p.RequestID)
	return c.searchHTML(ctx, "/v1/search/news", p.RequestID, p, opts)
}

// Images returns about a hundred Google Images results, each with its address, size and page.
func (c *Client) Images(ctx context.Context, p ImagesParams, opts ...CallOption) (*ImagesSearchResponse, error) {
	p.Format = jsonFormat(p.Format)
	var out ImagesSearchResponse
	p.RequestID = requestID(p.RequestID)
	return &out, c.search(ctx, "/v1/search/images", p.RequestID, p, &out, opts)
}

// ImagesHTML returns Google's Images page itself, as HTML.
func (c *Client) ImagesHTML(ctx context.Context, p ImagesParams, opts ...CallOption) (*HTMLPage, error) {
	p.Format = "html"
	p.RequestID = requestID(p.RequestID)
	return c.searchHTML(ctx, "/v1/search/images", p.RequestID, p, opts)
}

// Videos returns Google Videos results, with platform, channel, age and length.
func (c *Client) Videos(ctx context.Context, p VideosParams, opts ...CallOption) (*VideosSearchResponse, error) {
	p.Format = jsonFormat(p.Format)
	var out VideosSearchResponse
	p.RequestID = requestID(p.RequestID)
	return &out, c.search(ctx, "/v1/search/videos", p.RequestID, p, &out, opts)
}

// VideosHTML returns Google's Videos page itself, as HTML.
func (c *Client) VideosHTML(ctx context.Context, p VideosParams, opts ...CallOption) (*HTMLPage, error) {
	p.Format = "html"
	p.RequestID = requestID(p.RequestID)
	return c.searchHTML(ctx, "/v1/search/videos", p.RequestID, p, opts)
}

// Resolve returns the site addresses behind a search's pending /goto links. Free.
//
// Call it right after the search: the links are queued and their addresses come in one by one, all
// of a page's in 40-75 s. The answer is "pending" until then, and Resolved reads it again. With Wait, Resolve does that
// after each RetryAfter until the answer is "complete", for 200 s at most.
func (c *Client) Resolve(ctx context.Context, p ResolveParams, opts ...CallOption) (*ResolveResponse, error) {
	if p.ID == "" {
		return nil, fmt.Errorf("%w: ResolveParams.ID is the search's SearchMetadata.ID", ErrInvalidRequest)
	}
	cl := c.newCall(http.MethodPost, "/v1/resolve", opts)
	if err := cl.setBody(ResolveRequest{ID: p.ID, Links: p.Links}); err != nil {
		return nil, err
	}
	var out ResolveResponse
	if err := c.run(ctx, cl, &out); err != nil || !p.Wait {
		return &out, err
	}
	deadline := time.Now().Add(resolveWaitTimeout)
	for out.Status == "pending" {
		left := time.Until(deadline)
		if left <= 0 {
			break
		}
		pause := resolvePollDefault
		if out.RetryAfter > 0 {
			pause = time.Duration(out.RetryAfter) * time.Second
		}
		if err := c.sleep(ctx, min(pause, left)); err != nil {
			return &out, err
		}
		next, err := c.Resolved(ctx, p.ID)
		if err != nil {
			return &out, err
		}
		out = *next
	}
	return &out, nil
}

// Resolved returns what a search's /goto links resolved to so far (after Resolve). Free; Google is not asked.
func (c *Client) Resolved(ctx context.Context, searchID string) (*ResolveResponse, error) {
	if searchID == "" {
		return nil, fmt.Errorf("%w: pass the search's SearchMetadata.ID", ErrInvalidRequest)
	}
	var out ResolveResponse
	return &out, c.run(ctx, c.newCall(http.MethodGet, "/v1/resolve/"+url.PathEscape(searchID), nil), &out)
}

// Usage returns your searches, successes, failures and credits over a period within the last 24 hours. Free.
func (c *Client) Usage(ctx context.Context, p UsageParams) (*UsageResponse, error) {
	cl := c.newCall(http.MethodGet, "/v1/search/usage", nil)
	cl.query = period(p)
	var out UsageResponse
	return &out, c.run(ctx, cl, &out)
}

// UsageExport returns one page of your searches, one row each. NextCursor leads to the next page.
func (c *Client) UsageExport(ctx context.Context, p UsageParams) (*ExportResponse, error) {
	cl := c.newCall(http.MethodGet, "/v1/search/usage/export", nil)
	cl.query = period(p)
	cl.query.Set("format", "json")
	if p.Cursor != "" {
		cl.query.Set("cursor", p.Cursor)
	}
	if p.Limit > 0 {
		cl.query.Set("limit", strconv.Itoa(p.Limit))
	}
	if p.Order != "" {
		cl.query.Set("order", p.Order)
	}
	var out ExportResponse
	return &out, c.run(ctx, cl, &out)
}

// IterUsage yields every search of the period, following NextCursor:
//
//	for row, err := range client.IterUsage(ctx, scrapebeaver.UsageParams{Since: "6h"}) { ... }
func (c *Client) IterUsage(ctx context.Context, p UsageParams) iter.Seq2[Search, error] {
	return func(yield func(Search, error) bool) {
		if p.Limit == 0 {
			p.Limit = defaultUsagePageSize
		}
		for {
			page, err := c.UsageExport(ctx, p)
			if err != nil {
				yield(Search{}, err)
				return
			}
			for _, row := range page.Searches {
				if !yield(row, nil) {
					return
				}
			}
			if page.NextCursor == "" {
				return
			}
			p.Cursor = page.NextCursor
		}
	}
}

// Limits returns your concurrency and per-minute limits, and what is in use now. Free.
func (c *Client) Limits(ctx context.Context) (*ClientLimitsResponse, error) {
	var out ClientLimitsResponse
	return &out, c.run(ctx, c.newCall(http.MethodGet, "/v1/search/limits", nil), &out)
}

// Sending

type call struct {
	method    string
	path      string
	body      []byte
	query     url.Values
	timeout   time.Duration
	extra     map[string]any
	headers   map[string]string
	requestID string
	html      *HTMLPage
}

func (c *Client) newCall(method, path string, opts []CallOption) *call {
	cl := &call{method: method, path: path}
	for _, o := range opts {
		o(cl)
	}
	return cl
}

func (cl *call) setBody(params any) error {
	raw, err := json.Marshal(params)
	if err != nil {
		return err
	}
	if len(cl.extra) == 0 {
		cl.body = raw
		return nil
	}
	merged := map[string]any{}
	if err := json.Unmarshal(raw, &merged); err != nil {
		return err
	}
	for k, v := range cl.extra {
		merged[k] = v
	}
	cl.body, err = json.Marshal(merged)
	return err
}

func requestID(given string) string {
	if given != "" {
		return given
	}
	return newUUID()
}

func (c *Client) search(ctx context.Context, path, requestID string, params any, out any, opts []CallOption) error {
	cl := c.newCall(http.MethodPost, path, opts)
	cl.requestID = requestID
	if err := cl.setBody(params); err != nil {
		return err
	}
	return c.run(ctx, cl, out)
}

func (c *Client) searchHTML(ctx context.Context, path, requestID string, params any, opts []CallOption) (*HTMLPage, error) {
	page := &HTMLPage{}
	cl := c.newCall(http.MethodPost, path, opts)
	cl.requestID = requestID
	cl.html = page
	if err := cl.setBody(params); err != nil {
		return nil, err
	}
	return page, c.run(ctx, cl, nil)
}

func (c *Client) run(ctx context.Context, cl *call, out any) error {
	for attempt := 0; ; attempt++ {
		status, header, body, err := c.send(ctx, cl)
		if err != nil {
			if ctx.Err() != nil {
				return ctx.Err()
			}
			if attempt >= c.maxRetries {
				return fmt.Errorf("%w: %w", ErrConnection, err)
			}
			if err := c.sleep(ctx, backoff(attempt)); err != nil {
				return err
			}
			continue
		}
		if status >= 200 && status < 300 {
			if cl.html != nil {
				cl.html.HTML = string(body)
				cl.html.SearchID = header.Get("X-Search-Id")
				cl.html.Verdict = header.Get("X-Verdict")
				return nil
			}
			if err := json.Unmarshal(body, out); err != nil {
				return fmt.Errorf("scrapebeaver: reading the answer: %w", err)
			}
			return nil
		}
		apiErr := newAPIError(status, header, body, cl.requestID)
		wait, retry := retryWait(attempt, apiErr)
		if !retry || attempt >= c.maxRetries {
			if status == 502 && out != nil {
				_ = json.Unmarshal(body, out) // the typed answer, with its verdict
			}
			return apiErr
		}
		if err := c.sleep(ctx, wait); err != nil {
			return err
		}
	}
}

func (c *Client) send(ctx context.Context, cl *call) (int, http.Header, []byte, error) {
	timeout := c.timeout
	if cl.timeout > 0 {
		timeout = cl.timeout
	}
	ctx, cancel := context.WithTimeout(ctx, timeout)
	defer cancel()

	u := c.baseURL + cl.path
	if len(cl.query) > 0 {
		u += "?" + cl.query.Encode()
	}
	var body io.Reader
	if cl.body != nil {
		body = bytes.NewReader(cl.body)
	}
	req, err := http.NewRequestWithContext(ctx, cl.method, u, body)
	if err != nil {
		return 0, nil, nil, err
	}
	req.Header.Set("X-API-Key", c.apiKey)
	req.Header.Set("Accept", "application/json")
	req.Header.Set("User-Agent", "scrapebeaver-go/"+Version)
	if cl.body != nil {
		req.Header.Set("Content-Type", "application/json")
	}
	for k, v := range cl.headers {
		req.Header.Set(k, v)
	}
	resp, err := c.http.Do(req)
	if err != nil {
		return 0, nil, nil, err
	}
	defer resp.Body.Close()
	data, err := io.ReadAll(resp.Body)
	if err != nil {
		return 0, nil, nil, err
	}
	return resp.StatusCode, resp.Header, data, nil
}

func newAPIError(status int, header http.Header, body []byte, requestID string) *APIError {
	e := &APIError{StatusCode: status, Body: body, RequestID: requestID}
	var parsed struct {
		Error *struct {
			Code      string `json:"code"`
			Message   string `json:"message"`
			RequestID string `json:"request_id"`
			Details   []struct {
				Field   string `json:"field"`
				Message string `json:"message"`
			} `json:"details"`
		} `json:"error"`
		Detail         json.RawMessage `json:"detail"`
		Limit          string          `json:"limit"`
		Allowed        int             `json:"allowed"`
		RetryAfter     *int            `json:"retry_after"`
		Balance        int             `json:"balance"`
		SearchMetadata struct {
			Verdict string `json:"verdict"`
		} `json:"search_metadata"`
	}
	if json.Unmarshal(body, &parsed) == nil {
		if json.Unmarshal(parsed.Detail, &e.Detail) != nil {
			_ = json.Unmarshal(parsed.Detail, &e.Errors)
		}
		e.Limit, e.Allowed, e.Balance = parsed.Limit, parsed.Allowed, parsed.Balance
		e.Verdict = parsed.SearchMetadata.Verdict
		if parsed.RetryAfter != nil {
			e.RetryAfter = *parsed.RetryAfter
		}
		// The LLM API's errors: {"error": {code, message, retryable, request_id, details}}.
		if pe := parsed.Error; pe != nil {
			e.Code = pe.Code
			if e.Detail == "" {
				e.Detail = pe.Message
			}
			for _, d := range pe.Details {
				e.Detail += "; " + d.Field + ": " + d.Message
			}
			if e.RequestID == "" {
				e.RequestID = pe.RequestID
			}
			if e.Limit == "" {
				e.Limit = limitOfCode[pe.Code]
			}
		}
	}
	if s, err := strconv.Atoi(header.Get("Retry-After")); err == nil && (status == 503 || e.RetryAfter == 0) {
		e.RetryAfter = s
	}
	if status == 503 && header.Get("Retry-After") == "" {
		e.RetryAfter = 0
	}
	if e.Detail == "" && len(e.Errors) == 0 {
		e.Detail = http.StatusText(status)
	}
	return e
}

func retryWait(attempt int, e *APIError) (time.Duration, bool) {
	switch {
	case e.StatusCode == 503 && e.RetryAfter > 0:
		return min(time.Duration(e.RetryAfter)*time.Second, unavailableWaitMax), true
	case e.StatusCode == 429 && (e.Limit == "concurrency" || e.Limit == "rate"):
		if e.RetryAfter > 0 {
			return min(time.Duration(e.RetryAfter)*time.Second, limitWaitMax), true
		}
		return backoff(attempt), true
	case e.StatusCode == 409 && (attempt > 0 || e.Code == "idempotency_in_progress"):
		// The first request under the same request_id or Idempotency-Key is still running.
		return backoff(attempt), true
	}
	return 0, false
}

// The LLM API's 429 codes, by the names the search API gives the same limits.
var limitOfCode = map[string]string{"rate_limited": "rate", "concurrency_limited": "concurrency"}

func backoff(attempt int) time.Duration {
	d := math.Min(float64(backoffMax), float64(backoffBase)*math.Pow(2, float64(attempt)))
	return time.Duration(d * (0.5 + mrand.Float64()/2))
}

func sleepCtx(ctx context.Context, d time.Duration) error {
	t := time.NewTimer(d)
	defer t.Stop()
	select {
	case <-ctx.Done():
		return ctx.Err()
	case <-t.C:
		return nil
	}
}

func period(p UsageParams) url.Values {
	q := url.Values{}
	if p.Since != "" {
		q.Set("since", p.Since)
	}
	if !p.From.IsZero() {
		q.Set("from", p.From.UTC().Format(time.RFC3339))
	}
	if !p.To.IsZero() {
		q.Set("to", p.To.UTC().Format(time.RFC3339))
	}
	return q
}

func jsonFormat(f string) string {
	if f == "json" {
		return ""
	}
	return f
}

func firstEnv(names ...string) string {
	for _, n := range names {
		if v := os.Getenv(n); v != "" {
			return v
		}
	}
	return ""
}

func newUUID() string {
	var b [16]byte
	if _, err := rand.Read(b[:]); err != nil {
		panic(errors.Join(errors.New("scrapebeaver: no randomness for a request_id"), err))
	}
	b[6] = b[6]&0x0f | 0x40
	b[8] = b[8]&0x3f | 0x80
	return fmt.Sprintf("%x-%x-%x-%x-%x", b[0:4], b[4:6], b[6:8], b[8:10], b[10:16])
}
