//go:build live

// Against the real API: every method once, the errors a caller meets, and the retry guarantee.
// Runs only with the build tag and a key; spends about 10 credits:
//
//	SCRAPEBEAVER_API_KEY=... go test -tags live -run Live ./...
package scrapebeaver

import (
	"context"
	"crypto/rand"
	"errors"
	"fmt"
	"net/url"
	"os"
	"strings"
	"sync"
	"testing"
	"time"
)

var (
	liveOnce   sync.Once
	liveClient *Client
	livePage   *LightSearchResponse
	liveErr    error
)

// The client and one search, shared by the tests that only read it.
func live(t *testing.T) (*Client, *LightSearchResponse) {
	t.Helper()
	if os.Getenv("SCRAPEBEAVER_API_KEY") == "" && os.Getenv("SCRAPEBEAVER_KEY") == "" {
		t.Skip("needs SCRAPEBEAVER_API_KEY")
	}
	liveOnce.Do(func() {
		liveClient, liveErr = NewClient()
		if liveErr == nil {
			livePage, liveErr = liveClient.Search(liveCtx(t), SearchParams{Query: "best crm software", Country: "US", Locale: "en"})
		}
	})
	if liveErr != nil {
		t.Fatal(liveErr)
	}
	return liveClient, livePage
}

func liveCtx(t *testing.T) context.Context {
	c, cancel := context.WithTimeout(context.Background(), 2*time.Minute)
	t.Cleanup(cancel)
	return c
}

func isWebAddress(link string) bool {
	u, err := url.Parse(link)
	return err == nil && (u.Scheme == "https" || u.Scheme == "http") && u.Host != ""
}

func isGoogleWrapper(link string) bool {
	u, err := url.Parse(link)
	return err == nil && (u.Path == "/url" || u.Path == "/goto")
}

func uuid4() string {
	b := make([]byte, 16)
	_, _ = rand.Read(b)
	b[6], b[8] = b[6]&0x0f|0x40, b[8]&0x3f|0x80
	return fmt.Sprintf("%x-%x-%x-%x-%x", b[0:4], b[4:6], b[6:8], b[8:10], b[10:])
}

func TestLiveLimitsAndUsage(t *testing.T) {
	c, _ := live(t)
	if _, err := c.Limits(liveCtx(t)); err != nil {
		t.Fatal(err)
	}
	if _, err := c.Usage(liveCtx(t), UsageParams{Since: "24h"}); err != nil {
		t.Fatal(err)
	}
}

func TestLiveUsageReachesBack24HoursOnly(t *testing.T) {
	c, _ := live(t)
	_, err := c.Usage(liveCtx(t), UsageParams{Since: "7d"})
	if !errors.Is(err, ErrInvalidRequest) {
		t.Fatalf("want ErrInvalidRequest, got %v", err)
	}
}

func TestLiveUsageExportPagesAndIterates(t *testing.T) {
	c, _ := live(t)
	// The shared search and a second one make sure there are searches in the last 24 hours to export.
	if _, err := c.Search(liveCtx(t), SearchParams{Query: "crm for startups", Country: "US"}); err != nil {
		t.Fatal(err)
	}
	first, err := c.UsageExport(liveCtx(t), UsageParams{Since: "24h", Limit: 1})
	if err != nil || len(first.Searches) != 1 || first.NextCursor == "" {
		t.Fatalf("export: %v, %+v", err, first)
	}
	var rows []Search
	for row, err := range c.IterUsage(liveCtx(t), UsageParams{Since: "24h", Limit: 1}) {
		if err != nil {
			t.Fatal(err)
		}
		rows = append(rows, row)
		if len(rows) == 2 { // crosses a page boundary
			break
		}
	}
	if len(rows) != 2 {
		t.Fatalf("want 2 rows, got %d", len(rows))
	}
	for _, r := range rows {
		if r.Query == "" || r.RequestedAt == "" {
			t.Fatalf("row without query or time: %+v", r)
		}
	}
}

func TestLiveSearchIsTypedAndItsLinksAreAddresses(t *testing.T) {
	_, page := live(t)
	if page.SearchMetadata.Status != "Success" || !page.OrganicSuccess {
		t.Fatalf("status %s, verdict %s", page.SearchMetadata.Status, page.SearchMetadata.Verdict)
	}
	for _, r := range page.OrganicResults {
		// Either the site's address, or Google's /goto wrapper that Resolve turns into it.
		u, _ := url.Parse(r.Link)
		google := u != nil && (u.Host == "www.google.com" || u.Host == "google.com")
		if r.Position < 1 || !isWebAddress(r.Link) || (google && !isGoogleWrapper(r.Link)) {
			t.Fatalf("result %d: %q", r.Position, r.Link)
		}
	}
}

func TestLiveNextPage(t *testing.T) {
	c, page := live(t)
	if page.Pagination == nil || page.Pagination.NextStart == 0 {
		t.Fatal("no next_start")
	}
	page2, err := c.Search(liveCtx(t), SearchParams{Query: "best crm software", Country: "US", Locale: "en", Start: page.Pagination.NextStart})
	if err != nil {
		t.Fatal(err)
	}
	if !page2.OrganicSuccess || page2.Pagination.Current != 2 {
		t.Fatalf("page 2: success %v, current %d", page2.OrganicSuccess, page2.Pagination.Current)
	}
	seen := map[string]bool{}
	for _, r := range page.OrganicResults {
		seen[r.Link] = true
	}
	for _, r := range page2.OrganicResults {
		if seen[r.Link] {
			t.Fatalf("page 2 repeats %s", r.Link)
		}
	}
}

func TestLiveSeveralPagesInOneCall(t *testing.T) {
	c, _ := live(t)
	both, err := c.Search(liveCtx(t), SearchParams{Query: "python asyncio tutorial", Country: "US", Pages: 2})
	if err != nil {
		t.Fatal(err)
	}
	if len(both.Pages) != 2 {
		t.Fatalf("want 2 pages, got %d", len(both.Pages))
	}
}

func TestLiveSameRequestIDIsAnsweredFromStorage(t *testing.T) {
	c, _ := live(t)
	p := SearchParams{Query: "scrapebeaver sdk", Country: "US", RequestID: uuid4()}
	first, err := c.Search(liveCtx(t), p)
	if err != nil {
		t.Fatal(err)
	}
	again, err := c.Search(liveCtx(t), p)
	if err != nil {
		t.Fatal(err)
	}
	if again.SearchMetadata.ID != first.SearchMetadata.ID || len(again.OrganicResults) != len(first.OrganicResults) {
		t.Fatalf("ids %s and %s", first.SearchMetadata.ID, again.SearchMetadata.ID)
	}
}

func TestLiveSearchHTML(t *testing.T) {
	c, _ := live(t)
	page, err := c.SearchHTML(liveCtx(t), SearchParams{Query: "weather london", Country: "GB"})
	if err != nil {
		t.Fatal(err)
	}
	if !strings.Contains(strings.ToLower(page.HTML), "<html") || page.SearchID == "" {
		t.Fatalf("html %d bytes, search id %q", len(page.HTML), page.SearchID)
	}
}

func TestLiveResolve(t *testing.T) {
	c, page := live(t)
	resolved, err := c.Resolve(liveCtx(t), ResolveParams{ID: page.SearchMetadata.ID})
	if err != nil {
		t.Fatal(err)
	}
	if resolved.ID != page.SearchMetadata.ID || resolved.Status == "" {
		t.Fatalf("%+v", resolved)
	}
	again, err := c.Resolved(liveCtx(t), page.SearchMetadata.ID)
	if err != nil || again.ID != page.SearchMetadata.ID {
		t.Fatal(err, again)
	}
	switch again.Status {
	case "complete", "pending", "not_requested":
	default:
		t.Fatalf("status %q", again.Status)
	}
}

// LLM answers: about 4 credits (one ChatGPT answer, one Gemini task cancelled or answered)

func TestLiveLLMEnginesAndLimits(t *testing.T) {
	c, _ := live(t)
	engines, err := c.LLM.Engines(liveCtx(t))
	if err != nil {
		t.Fatal(err)
	}
	seen := map[string]bool{}
	for _, e := range engines {
		seen[e.Engine] = true
	}
	if !seen["chatgpt"] || !seen["gemini"] {
		t.Fatalf("engines %+v", engines)
	}
	if l, err := c.LLM.Limits(liveCtx(t)); err != nil || l.BulkMaxItems < 1 {
		t.Fatal(err, l)
	}
}

func TestLiveLLMAskReturnsTheAnswerWithSources(t *testing.T) {
	c, _ := live(t)
	ctx, cancel := context.WithTimeout(context.Background(), 6*time.Minute)
	defer cancel()
	task, err := c.LLM.Ask(ctx, "chatgpt", "Name three popular CRM tools for small businesses.", LLMAskParams{Tag: "sdk-live"})
	if err != nil || task.Status != "completed" || task.Answer == nil || task.Answer.Text == "" || task.CreditsCharged == 0 {
		t.Fatalf("%v %+v", err, task)
	}
	if got, err := c.LLM.Get(liveCtx(t), task.ID, 0); err != nil || got.ID != task.ID {
		t.Fatal(err, got)
	}
	found, err := c.LLM.Tasks(liveCtx(t), LLMTasksParams{Tag: "sdk-live", Limit: 5})
	if err != nil {
		t.Fatal(err)
	}
	for _, f := range found.Tasks {
		if f.ID == task.ID {
			return
		}
	}
	t.Fatal("the task is not in Tasks")
}

func TestLiveLLMCreateThenCancelChargesNothing(t *testing.T) {
	c, _ := live(t)
	key := uuid4()
	task, err := c.LLM.Create(liveCtx(t), "gemini", "What is the capital of France?", LLMTaskParams{IdempotencyKey: key})
	if err != nil {
		t.Fatal(err)
	}
	same, err := c.LLM.Create(liveCtx(t), "gemini", "What is the capital of France?", LLMTaskParams{IdempotencyKey: key})
	if err != nil || same.ID != task.ID {
		t.Fatal(err, same)
	}
	cancelled, err := c.LLM.Cancel(liveCtx(t), task.ID)
	if errors.Is(err, ErrConflict) {
		return // it finished first
	}
	if err != nil || cancelled.Status != "cancelled" || cancelled.CreditsCharged != 0 {
		t.Fatal(err, cancelled)
	}
}

func TestLiveLLMUnknownEngineIsAnInvalidRequest(t *testing.T) {
	c, _ := live(t)
	_, err := c.LLM.Create(liveCtx(t), "no-such-engine", "hi", LLMTaskParams{})
	var e *APIError
	if !errors.Is(err, ErrInvalidRequest) || !errors.As(err, &e) || e.Code == "" {
		t.Fatalf("want ErrInvalidRequest with a code, got %v", err)
	}
}

func TestLiveLLMUsage(t *testing.T) {
	c, _ := live(t)
	if _, err := c.LLM.Usage(liveCtx(t), LLMUsageParams{Since: "7d"}); err != nil {
		t.Fatal(err)
	}
	page, err := c.LLM.UsageExport(liveCtx(t), LLMUsageParams{Since: "7d", Limit: 2})
	if err != nil || len(page.Tasks) > 2 {
		t.Fatal(err, page)
	}
}

// Account: free

func TestLiveAccountBalanceAndLedger(t *testing.T) {
	c, _ := live(t)
	if b, err := c.Account.Balance(liveCtx(t)); err != nil || b.MonthRenewsAt == "" && b.Available == 0 {
		t.Fatal(err, b)
	}
	ledger, err := c.Account.Ledger(liveCtx(t), LedgerParams{Limit: 3})
	if err != nil || len(ledger.Lines) > 3 {
		t.Fatal(err, ledger)
	}
}

func TestLiveNews(t *testing.T) {
	c, _ := live(t)
	news, err := c.News(liveCtx(t), NewsParams{Query: "electric cars", Country: "US", TimeRange: "week"})
	if err != nil {
		t.Fatal(err)
	}
	if len(news.NewsResults) == 0 {
		t.Fatal("no news")
	}
	for _, a := range news.NewsResults {
		if !isWebAddress(a.Link) {
			t.Fatalf("news link %q", a.Link)
		}
	}
}

func TestLiveImages(t *testing.T) {
	c, _ := live(t)
	images, err := c.Images(liveCtx(t), ImagesParams{Query: "red panda", Country: "US"})
	if err != nil {
		t.Fatal(err)
	}
	if len(images.ImageResults) <= 10 {
		t.Fatalf("%d images", len(images.ImageResults))
	}
}

func TestLiveVideos(t *testing.T) {
	c, _ := live(t)
	videos, err := c.Videos(liveCtx(t), VideosParams{Query: "how to make sourdough", Country: "US"})
	if err != nil {
		t.Fatal(err)
	}
	if len(videos.VideoResults) == 0 {
		t.Fatal("no videos")
	}
	for _, v := range videos.VideoResults {
		if !isWebAddress(v.Link) {
			t.Fatalf("video link %q", v.Link)
		}
	}
}

func TestLiveAIOverviewEndpoint(t *testing.T) {
	c, _ := live(t)
	answer, err := c.AIOverview(liveCtx(t), AIOverviewParams{Query: "how do heat pumps work", Country: "US"})
	if err != nil {
		t.Fatal(err)
	}
	if answer.SearchMetadata.ID == "" {
		t.Fatal("no search id")
	}
}

func TestLiveWrongKeyIsAnAuthenticationError(t *testing.T) {
	live(t)
	c, err := NewClient(WithAPIKey("psk_not_a_real_key"))
	if err != nil {
		t.Fatal(err)
	}
	_, err = c.Limits(liveCtx(t))
	var apiErr *APIError
	if !errors.Is(err, ErrAuthentication) || !errors.As(err, &apiErr) || apiErr.StatusCode != 401 {
		t.Fatalf("want 401 ErrAuthentication, got %v", err)
	}
}

func TestLiveInvalidRequestIsRejectedWithItsReasons(t *testing.T) {
	c, _ := live(t)
	_, err := c.Search(liveCtx(t), SearchParams{Query: "coffee", Num: 10_000})
	var apiErr *APIError
	if !errors.Is(err, ErrInvalidRequest) || !errors.As(err, &apiErr) || apiErr.StatusCode != 422 {
		t.Fatalf("want 422 ErrInvalidRequest, got %v", err)
	}
}

func TestLiveTimeoutIsAConnectionError(t *testing.T) {
	live(t)
	c, err := NewClient(WithTimeout(time.Millisecond), WithMaxRetries(0))
	if err != nil {
		t.Fatal(err)
	}
	if _, err := c.Limits(liveCtx(t)); !errors.Is(err, ErrConnection) {
		t.Fatalf("want ErrConnection, got %v", err)
	}
}

func TestLiveUnreachableHostIsAConnectionError(t *testing.T) {
	live(t)
	c, err := NewClient(WithBaseURL("https://127.0.0.1:9"), WithMaxRetries(1))
	if err != nil {
		t.Fatal(err)
	}
	if _, err := c.Limits(liveCtx(t)); !errors.Is(err, ErrConnection) {
		t.Fatalf("want ErrConnection, got %v", err)
	}
}

func TestLiveCallsRunAtOnce(t *testing.T) {
	c, _ := live(t)
	var wg sync.WaitGroup
	errs := make([]error, 2)
	for i, q := range []string{"technology", "science"} {
		wg.Add(1)
		go func() {
			defer wg.Done()
			_, errs[i] = c.News(liveCtx(t), NewsParams{Query: q, Country: "US"})
		}()
	}
	wg.Wait()
	if err := errors.Join(errs...); err != nil {
		t.Fatal(err)
	}
}
