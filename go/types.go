// Code generated from openapi/openapi.json by scripts/gen_go.py. DO NOT EDIT.

package scrapebeaver

// A paid placement. Present only on the full tier: `curl` is served an empty ads container.
type AdResponse struct {
	Position      int     `json:"position,omitempty"`
	Block         string  `json:"block,omitempty"`
	Title         string  `json:"title,omitempty"`
	Link          string  `json:"link,omitempty"`
	DisplayedLink string  `json:"displayed_link,omitempty"`
	Description   string  `json:"description,omitempty"`
	Price         string  `json:"price,omitempty"`
	Rating        float64 `json:"rating,omitempty"`
	ReviewCount   int     `json:"review_count,omitempty"`
}

// What `/v1/search/ai-overview` takes: a query, and where it is asked from.
type AIOverviewRequest struct {
	// What to ask Google.
	Query   string `json:"query,omitempty"`
	Country string `json:"country,omitempty"`
	// The page's language (`hl`). Google writes overviews in some languages and countries only.
	Locale string `json:"locale,omitempty"`
	// Ask as if from this place: a Google UULE, as on `/v1/search/light`.
	UULE        string `json:"uule,omitempty"`
	MaxAttempts int    `json:"max_attempts,omitempty"`
	// Your id for this request. Sent again for the same request it is answered from what is stored; sent
	// again for a different one, or after another endpoint answered it, it is refused with 409.
	RequestID string `json:"request_id,omitempty"`
}

// AiOverviewResponse
type AIOverviewResponse struct {
	// The overview's text. With sources: a paragraph or heading per line, list items after `•`.
	Text string `json:"text,omitempty"`
	// The pages Google cites for it. On `/v1/search/light`.
	Sources []AISourceResponse `json:"sources,omitempty"`
	// `page`: it came in the results page. `async`: Google loads it after the page, and it was asked for.
	Via string `json:"via,omitempty"`
}

// What `/v1/search/ai-overview` answers: the overview of a search, and nothing else of its page.
type AIOverviewSearchResponse struct {
	SearchMetadata   *SearchMetadata   `json:"search_metadata,omitempty"`
	SearchParameters *SearchParameters `json:"search_parameters,omitempty"`
	// The overview, with the pages Google cites for it. Absent when Google gave none for the query: it
	// writes one for some queries, languages and countries only.
	AIOverview *AIOverviewResponse `json:"ai_overview,omitempty"`
	// What the results page showed of an overview: `complete`, `thinking` (Google was still writing it) or
	// `absent`.
	AIState string `json:"ai_state,omitempty"`
	Error   string `json:"error,omitempty"`
}

// AiSourceResponse
type AISourceResponse struct {
	// The source page's title, as Google's source card shows it.
	Title string `json:"title,omitempty"`
	// Where the card leads, resolved like a result's `link`.
	Link string `json:"link,omitempty"`
	// Google's own wrapper, present when `link` was resolved past it.
	RedirectLink string `json:"redirect_link,omitempty"`
}

// A client's limits. With limits enforced, also what it has in use at this moment.
type ClientLimitsResponse struct {
	// False while the limits are not applied: nothing is refused for them.
	Enforced bool `json:"enforced,omitempty"`
	// The account's limits: every request of the client counts on them together, whichever product and
	// endpoint it is of.
	Account *TierLimitsNow `json:"account,omitempty"`
	// `full` and `rendered`: the caps of `/v1/search` and `/v1/search/rendered`, which a request of theirs
	// is held to besides the account's. `light` is the account's own numbers again, for a reader from
	// before the account's limits were one count.
	Tiers map[string]TierLimitsNow `json:"tiers,omitempty"`
}

// ConcurrencyNow
type ConcurrencyNow struct {
	// Searches the client may have in flight on this tier.
	Limit int `json:"limit,omitempty"`
	// Searches counted against it right now. Null unless limits are enforced.
	InFlight int `json:"in_flight,omitempty"`
}

// ExportResponse
type ExportResponse struct {
	// The period the rows cover, as it was resolved.
	Period map[string]any `json:"period,omitempty"`
	// The searches of the period in the order asked for, one page.
	Searches []Search `json:"searches,omitempty"`
	// Pass as `cursor` for the next page; null on the last one.
	NextCursor string `json:"next_cursor,omitempty"`
}

// What was used over a period. A search is one request to a search endpoint (`/v1/search/light`,
// `/v1/search`), however many attempts it took; a repeated `request_id` and a request refused at
// the door are not searches.
type Figures struct {
	// Searches made.
	Searches int `json:"searches,omitempty"`
	// Searches that returned a page of results.
	Succeeded int `json:"succeeded,omitempty"`
	// Searches that returned no results: CAPTCHA, no profile, timeout.
	Failed int `json:"failed,omitempty"`
	// succeeded / searches, 0 to 1; null without searches.
	SuccessRate float64 `json:"success_rate,omitempty"`
	// Credits those searches cost: each one that succeeded, its endpoint's number.
	Credits int `json:"credits,omitempty"`
	// Physical attempts behind those searches, retries included.
	Attempts int `json:"attempts,omitempty"`
	// Bytes received from Google for them.
	BandwidthBytes int `json:"bandwidth_bytes,omitempty"`
}

// HTTPValidationError
type HTTPValidationError struct {
	Detail []ValidationError `json:"detail,omitempty"`
}

// ImageItem
type ImageItem struct {
	// The image's place on the page, from 1.
	Position int    `json:"position,omitempty"`
	Title    string `json:"title,omitempty"`
	// The page the image is on.
	Link string `json:"link,omitempty"`
	// The site, as Google names it under the image.
	Source string `json:"source,omitempty"`
	// The image itself, at its site.
	Image       string `json:"image,omitempty"`
	ImageWidth  int    `json:"image_width,omitempty"`
	ImageHeight int    `json:"image_height,omitempty"`
	// Google's small copy of the image.
	Thumbnail       string `json:"thumbnail,omitempty"`
	ThumbnailWidth  int    `json:"thumbnail_width,omitempty"`
	ThumbnailHeight int    `json:"thumbnail_height,omitempty"`
}

// ImagesParameters
type ImagesParameters struct {
	Engine string `json:"engine,omitempty"`
	Q      string `json:"q,omitempty"`
	GL     string `json:"gl,omitempty"`
	HL     string `json:"hl,omitempty"`
	// The time window, when the request asked for one.
	TimeRange string `json:"time_range,omitempty"`
	// The safe-search level, when the request asked for one.
	Safe string `json:"safe,omitempty"`
}

// What a caller may ask of Google Images. The tab's first page, about a hundred images: it has no
// `start`,
// since Google loads what follows as a browser scrolls, and not by an address.
type ImagesSearchRequest struct {
	// What to look for.
	Query string `json:"query,omitempty"`
	// The country the results are for (`gl`), two letters.
	Country string `json:"country,omitempty"`
	// The page's language (`hl`).
	Locale string `json:"locale,omitempty"`
	// Only results from the past day, week, month or year. Omitted: any time.
	TimeRange string `json:"time_range,omitempty"`
	// Safe search. Omitted or `off`: unfiltered.
	Safe string `json:"safe,omitempty"`
	// What an answered request returns. `json`: the results. `html`: Google's page itself as `text/html`,
	// with the request's id and verdict in the `X-Search-Id` and `X-Verdict` headers. `both`: the results
	// with the page added as `html`. The page comes only with the request that asked Google: it is not
	// stored, so a repeated `request_id` is answered without it (`both`) or refused with 409 (`html`).
	Format string `json:"format,omitempty"`
	// How many times Google is asked at most, each through another session.
	MaxAttempts int `json:"max_attempts,omitempty"`
	// Your id for this request. Sent again for the same request it is answered from what is stored; sent
	// again for a different one (another query, another parameter, another endpoint) it is refused with
	// 409. Use a new one for every page.
	RequestID string `json:"request_id,omitempty"`
}

// ImagesSearchResponse
type ImagesSearchResponse struct {
	SearchMetadata   *PageMetadata     `json:"search_metadata,omitempty"`
	SearchParameters *ImagesParameters `json:"search_parameters,omitempty"`
	ImageResults     []ImageItem       `json:"image_results,omitempty"`
	// Google's page, for `format: "both"`.
	HTML string `json:"html,omitempty"`
}

// KeyFigures
type KeyFigures struct {
	// Searches made.
	Searches int `json:"searches,omitempty"`
	// Searches that returned a page of results.
	Succeeded int `json:"succeeded,omitempty"`
	// Searches that returned no results: CAPTCHA, no profile, timeout.
	Failed int `json:"failed,omitempty"`
	// succeeded / searches, 0 to 1; null without searches.
	SuccessRate float64 `json:"success_rate,omitempty"`
	// Credits those searches cost: each one that succeeded, its endpoint's number.
	Credits int `json:"credits,omitempty"`
	// Physical attempts behind those searches, retries included.
	Attempts int `json:"attempts,omitempty"`
	// Bytes received from Google for them.
	BandwidthBytes int `json:"bandwidth_bytes,omitempty"`
	// The key's first characters, as `keys list` shows them.
	Prefix string `json:"prefix,omitempty"`
	// The key's label, given when it was issued.
	Label string `json:"label,omitempty"`
}

// KnowledgeGraphResponse
type KnowledgeGraphResponse struct {
	Title       string  `json:"title,omitempty"`
	Subtitle    string  `json:"subtitle,omitempty"`
	Rating      float64 `json:"rating,omitempty"`
	ReviewCount int     `json:"review_count,omitempty"`
	Description string  `json:"description,omitempty"`
}

// What `/v1/search/light` takes: the shared body, and several pages of a search in one call.
type LightSearchRequest struct {
	// What to search for. Or `url`.
	Query string `json:"query,omitempty"`
	// Your own Google results URL, fetched as given (on its host's `www.`), instead of `query`: https, a
	// Google host, the path `/search`, a `q`, and the full results page (no `tbm`, no `udm` but 0).
	// `start` and `uule` in it follow the rules of the fields. Not together with `query`, `country`,
	// `locale`, `num`, `start`, `safe`, `time_range` or `uule`: the URL carries them.
	URL     string `json:"url,omitempty"`
	Engine  string `json:"engine,omitempty"`
	Country string `json:"country,omitempty"`
	Locale  string `json:"locale,omitempty"`
	// `mobile`: the page Google serves an Android phone; `iphone` and `ipad`: the page Safari on an iPhone
	// or an iPad gets. On `/v1/search/light` only; `/v1/search` refuses them with 422. Omitted or
	// `desktop`: the desktop page. Pages 2 and on follow the same device's page 1.
	Device string `json:"device,omitempty"`
	// Safe search. Omitted or `off`: unfiltered. Google has one filter, so `moderate` and `strict` both
	// turn it on.
	Safe string `json:"safe,omitempty"`
	// Only results from the past day, week, month or year. Omitted: any time.
	TimeRange string `json:"time_range,omitempty"`
	// Search as if from this place: a Google UULE that names it (`w+CAIQICI…`: a postal code, a city, a
	// state). Results, local ones above all, are Google's for that place, whatever address the request
	// leaves from. A UULE of coordinates (`a+…`) is refused with 422: Google keeps a device location with
	// the session. On `/v1/search/light` only; `/v1/search` refuses `uule` with 422.
	UULE string `json:"uule,omitempty"`
	// Passed to Google as it is. Google decides the page size and returns about ten results.
	Num int `json:"num,omitempty"`
	// Offset of the first result: 0 or omitted is the first page, 10 the second, up to 190 (page 20). Each
	// page is a request of its own; the answer's `pagination.next_start` is the value for the next one.
	Start int `json:"start,omitempty"`
	// What an answered search returns. `json`: the parsed results. `html`: the page itself as `text/html`,
	// with the search's id (`search_metadata.id`), its verdict and its count of asks in the `X-Search-Id`,
	// `X-Verdict` and `X-Attempts` headers. `both`: the results with the page added as `html`. The page
	// comes only with the request that searched: it is not stored, so a repeated `request_id` is answered
	// without it (`both`) or refused with 409 (`html`).
	Format string `json:"format,omitempty"`
	// Also get the AI Overview where Google loads it after the page. An overview that is in the page is
	// always returned, with its sources, and costs nothing. Where Google loads it afterwards, this asks
	// for it too, which can add a few seconds; a search whose overview cannot be had still returns its
	// results. First page only. On `/v1/search/light` only; `/v1/search` refuses it with 422. Not with
	// `format: "html"`, whose answer is the page itself.
	AIOverview  bool `json:"ai_overview,omitempty"`
	MaxAttempts int  `json:"max_attempts,omitempty"`
	// Your id for this request. Sent again for the same search it is answered from what is stored; sent
	// again for a different one (another `start`, `query`, `url`, `country`, `locale`, `device`, `num`,
	// `safe`, `time_range` or `uule`) it is refused with 409. Use a new one for every page.
	RequestID string `json:"request_id,omitempty"`
	// Pages 1..`pages` in one call, asked one after another, each through the Google session (cookies and
	// exit) that served the page before it and by that page's own next-page link, so the pages are one set
	// of results. A page asked by a separate call reaches the same session only while it is held for it
	// (10 s). The call stops at the first page that does not come back, and starts no page past 12 s,
	// answering with the pages it has: in `pages`, with `pages_stopped` saying why fewer came. Each page
	// is a search of its own: its own `search_metadata.id`, counted as one. From page 1 (no `start`), not
	// with `url`, and with `format` `json` or `both`. With `request_id`, page n is stored under
	// `<request_id>:p<n>`.
	Pages int `json:"pages,omitempty"`
}

// What `/v1/search/light` answers: one page, and with `pages` above 1 every page the call served.
type LightSearchResponse struct {
	SearchMetadata    *SearchMetadata           `json:"search_metadata,omitempty"`
	SearchParameters  *SearchParameters         `json:"search_parameters,omitempty"`
	SearchInformation *SearchInformation        `json:"search_information,omitempty"`
	OrganicResults    []OrganicResult           `json:"organic_results,omitempty"`
	OrganicSuccess    bool                      `json:"organic_success,omitempty"`
	Pagination        *Pagination               `json:"pagination,omitempty"`
	KnowledgeGraph    *KnowledgeGraphResponse   `json:"knowledge_graph,omitempty"`
	AIOverview        *AIOverviewResponse       `json:"ai_overview,omitempty"`
	RelatedQuestions  []RelatedQuestionResponse `json:"related_questions,omitempty"`
	RelatedSearches   []RelatedSearchResponse   `json:"related_searches,omitempty"`
	LocalResults      []LocalResultResponse     `json:"local_results,omitempty"`
	Ads               []AdResponse              `json:"ads,omitempty"`
	// The page the results were read from, as it was fetched. Only for `format: "both"`.
	HTML  string `json:"html,omitempty"`
	Error string `json:"error,omitempty"`
	// With `pages` above 1 and page 1 served: every page served, page 1 first, each as a page alone is
	// answered (the fields above are page 1's too). Each was a search of its own; a page that did not come
	// back is not in it. Absent otherwise.
	Pages []SearchResponse `json:"pages,omitempty"`
	// Why fewer pages than asked came back: the verdict of the page that did not (`no_results` when Google
	// had no more), `capacity`, `monthly` (the plan's searches this month are used), `clock` (no page is
	// started past 12 s), `conflict`, `error`, or, for a repeated `request_id`, `not_asked` (the call that
	// searched never asked that page). Absent when all of them did.
	PagesStopped string `json:"pages_stopped,omitempty"`
}

// A `429`: which of the client's limits the request met, and when to send it again.
type LimitRefused struct {
	Detail string `json:"detail,omitempty"`
	// `concurrency`: too many searches in flight. `rate`: too many started per minute. `monthly`: the
	// plan's searches this month are used; `retry_after` runs to the next month.
	Limit string `json:"limit,omitempty"`
	// The limit's value: searches in flight, searches started per minute, or searches a month.
	Allowed int `json:"allowed,omitempty"`
	// Seconds to wait; the same number as the `Retry-After` header.
	RetryAfter int `json:"retry_after,omitempty"`
}

// LocalResultResponse
type LocalResultResponse struct {
	Title       string  `json:"title,omitempty"`
	Rating      float64 `json:"rating,omitempty"`
	ReviewCount int     `json:"review_count,omitempty"`
	PriceLevel  string  `json:"price_level,omitempty"`
	Category    string  `json:"category,omitempty"`
	Address     string  `json:"address,omitempty"`
	Hours       string  `json:"hours,omitempty"`
}

// NewsMetadata
type NewsMetadata struct {
	// The service's id of this request.
	ID string `json:"id,omitempty"`
	// `Success` or `Failed`.
	Status string `json:"status,omitempty"`
	// `ok`: articles. Anything else comes with status 502 and says what stood in the page's place; `empty`
	// is a results page with no article read from it, which is also what a query Google has no news for
	// ends as.
	Verdict string `json:"verdict,omitempty"`
	// Seconds the request took, as the request that asked Google ran.
	TotalTimeTaken float64 `json:"total_time_taken,omitempty"`
}

// NewsPagination
type NewsPagination struct {
	// The page this is, from 1.
	Current int `json:"current,omitempty"`
	// The `start` of the next page; absent when this page was not a full one.
	NextStart int `json:"next_start,omitempty"`
}

// NewsParameters
type NewsParameters struct {
	Engine string `json:"engine,omitempty"`
	Q      string `json:"q,omitempty"`
	GL     string `json:"gl,omitempty"`
	HL     string `json:"hl,omitempty"`
	// The time window, when the request asked for one.
	TimeRange string `json:"time_range,omitempty"`
	// The safe-search level, when the request asked for one.
	Safe string `json:"safe,omitempty"`
	// The offset the page was asked for: 0 is the first page.
	Start int `json:"start,omitempty"`
}

// NewsResult
type NewsResult struct {
	// The article's place on the page, from 1.
	Position int    `json:"position,omitempty"`
	Title    string `json:"title,omitempty"`
	// Where the article is. Google gives a link of its own that leads there; it is followed for you, and
	// where that could not be done in time this is Google's link, with no `redirect_link`.
	Link string `json:"link,omitempty"`
	// Google's own link, once `link` is where it leads.
	RedirectLink string `json:"redirect_link,omitempty"`
	// The publisher, as Google names it.
	Source string `json:"source,omitempty"`
	// How long ago it was published, as Google words it ("13 hours ago").
	Date string `json:"date,omitempty"`
	// When it was published, in UTC.
	PublishedAt string `json:"published_at,omitempty"`
	// The article's text as the page shows it.
	Snippet string `json:"snippet,omitempty"`
}

// What a caller may ask of Google News.
type NewsSearchRequest struct {
	// What to look for in the news.
	Query string `json:"query,omitempty"`
	// The country the news is for (`gl`), as two letters.
	Country string `json:"country,omitempty"`
	// The language of the page (`hl`). An article's `date` is worded in it.
	Locale string `json:"locale,omitempty"`
	// Only articles from the past day, week, month or year. Omitted: any time.
	TimeRange string `json:"time_range,omitempty"`
	// Safe search. Omitted or `off`: unfiltered.
	Safe string `json:"safe,omitempty"`
	// Offset of the first article: 0 or omitted is the first page, 10 the second. Each page is a request
	// of its own; the answer's `pagination.next_start` is the value for the next one.
	Start int `json:"start,omitempty"`
	// What an answered request returns. `json`: the articles. `html`: Google's page itself as `text/html`,
	// with the request's id and verdict in the `X-Search-Id` and `X-Verdict` headers. `both`: the articles
	// with the page added as `html`. The page comes only with the request that asked Google: it is not
	// stored, so a repeated `request_id` is answered without it (`both`) or refused with 409 (`html`).
	Format string `json:"format,omitempty"`
	// How many times Google is asked at most, each through another session.
	MaxAttempts int `json:"max_attempts,omitempty"`
	// Your id for this request. Sent again for the same request it is answered from what is stored; sent
	// again for a different one (another `query`, `country`, `locale`, `time_range`, `safe` or `start`, or
	// another endpoint) it is refused with 409. Use a new one for every page.
	RequestID string `json:"request_id,omitempty"`
}

// NewsSearchResponse
type NewsSearchResponse struct {
	SearchMetadata   *NewsMetadata   `json:"search_metadata,omitempty"`
	SearchParameters *NewsParameters `json:"search_parameters,omitempty"`
	NewsResults      []NewsResult    `json:"news_results,omitempty"`
	Pagination       *NewsPagination `json:"pagination,omitempty"`
	// Google's page, for `format: "both"`.
	HTML string `json:"html,omitempty"`
}

// OrganicResult
type OrganicResult struct {
	Position int    `json:"position,omitempty"`
	Title    string `json:"title,omitempty"`
	// Where the result leads. Still Google's /goto wrapper when it could not be resolved.
	Link string `json:"link,omitempty"`
	// Google's /goto wrapper the result was served with; equals link when unresolved.
	RedirectLink string `json:"redirect_link,omitempty"`
	// `pending` when `link` is still Google's `/goto`: `POST /v1/resolve` gives its address.
	LinkStatus              string   `json:"link_status,omitempty"`
	DisplayedLink           string   `json:"displayed_link,omitempty"`
	Snippet                 string   `json:"snippet,omitempty"`
	SnippetHighlightedWords []string `json:"snippet_highlighted_words,omitempty"`
	Date                    string   `json:"date,omitempty"`
	Source                  string   `json:"source,omitempty"`
}

// PageMetadata
type PageMetadata struct {
	// The service's id of this request.
	ID string `json:"id,omitempty"`
	// `Success` or `Failed`.
	Status string `json:"status,omitempty"`
	// `ok`: results. Anything else comes with status 502 and says what stood in the page's place; `empty`
	// is a results page nothing was read from, which is also what a query Google has nothing for ends as.
	Verdict string `json:"verdict,omitempty"`
	// Seconds the request took, as the request that asked Google ran.
	TotalTimeTaken float64 `json:"total_time_taken,omitempty"`
}

// Which page an answer is, and how to ask for the next one.
type Pagination struct {
	// The page number, from 1.
	Current int `json:"current,omitempty"`
	// The `start` to send for the next page. Left out after a page that did not answer and on the deepest
	// page supported. It says where the next page would begin, not that Google has one.
	NextStart int `json:"next_start,omitempty"`
}

// A `402`: the account's credits are used. Nothing was searched; it does not come back by waiting.
type PaymentRequired struct {
	Detail string `json:"detail,omitempty"`
	// `credits`: the paid plan's credits are used.
	Limit string `json:"limit,omitempty"`
	// Credits left: 0, or a few below it when searches that started together all ran.
	Balance int `json:"balance,omitempty"`
}

// One product's share of the period: Google Search (`google_serp`), Google News (`google_news`).
type ProductFigures struct {
	Product string `json:"product,omitempty"`
	// Requests made to the product's endpoints.
	Requests int `json:"requests,omitempty"`
	// Requests that answered with results.
	Succeeded int `json:"succeeded,omitempty"`
	// Credits they cost.
	Credits int `json:"credits,omitempty"`
}

// RateNow
type RateNow struct {
	// Searches the client may start per minute on this tier.
	PerMinute int `json:"per_minute,omitempty"`
	// Searches that may start back to back before that pace applies.
	Burst int `json:"burst,omitempty"`
	// Searches the rate still allows right now; never above `burst`. The limit on searches in flight
	// applies apart from it. Null unless limits are enforced.
	Remaining int `json:"remaining,omitempty"`
}

// RelatedQuestionResponse
type RelatedQuestionResponse struct {
	Question string `json:"question,omitempty"`
	Snippet  string `json:"snippet,omitempty"`
	Title    string `json:"title,omitempty"`
	Link     string `json:"link,omitempty"`
	// Google's /goto wrapper the answer was served with; equals link when unresolved.
	RedirectLink string `json:"redirect_link,omitempty"`
}

// RelatedSearchResponse
type RelatedSearchResponse struct {
	Query string `json:"query,omitempty"`
	Link  string `json:"link,omitempty"`
}

// `POST /v1/resolve`: a search's /goto links, resolved once Google lets them through.
type ResolveRequest struct {
	// The search's `search_metadata.id`.
	ID string `json:"id,omitempty"`
	// At most 50 of the search's `/goto` links, each exactly as the search returned it in `link`. Without
	// it, every link of the search that came as a `/goto`, up to 50, in the search's order.
	Links []string `json:"links,omitempty"`
	// Asked before Google lets the page's links through (about 150 s after the search): false answers
	// `pending` at once, with `retry_after`; true holds the call open until then and resolves, so the call
	// may take up to about 160 s.
	Wait bool `json:"wait,omitempty"`
}

// ResolveResponse
type ResolveResponse struct {
	// The search's id.
	ID string `json:"id,omitempty"`
	// `complete`: every link has its address, or none to find. `partial`: some ran out of time; call again
	// after `retry_after` and only those are asked. `pending`: Google does not let the search's links
	// through yet; nothing was asked, call again after `retry_after`.
	Status string `json:"status,omitempty"`
	// Seconds to wait before calling again.
	RetryAfter int            `json:"retry_after,omitempty"`
	Links      []ResolvedLink `json:"links,omitempty"`
}

// ResolvedLink
type ResolvedLink struct {
	// The result's position in the search.
	Position int `json:"position,omitempty"`
	// The `/goto` link as the search returned it.
	Link string `json:"link,omitempty"`
	// Where it leads. Null when not found: for good in a `complete` answer (Google answered with something
	// other than a site), for now in a `partial` or `pending` one.
	URL string `json:"url,omitempty"`
}

// Search
type Search struct {
	// The `request_id` the search was sent with, if any.
	RequestID string `json:"request_id,omitempty"`
	// What was searched for.
	Query string `json:"query,omitempty"`
	// The country it was searched from.
	Country string `json:"country,omitempty"`
	// Prefix of the key that sent it.
	Key string `json:"key,omitempty"`
	// Label of the key that sent it.
	KeyLabel string `json:"key_label,omitempty"`
	// The tier it was served on, as `/v1/limits` names it.
	Tier string `json:"tier,omitempty"`
	// When it was received, UTC.
	RequestedAt string `json:"requested_at,omitempty"`
	// `succeeded`, `failed`, or `running` while it is still being served.
	Status string `json:"status,omitempty"`
	// Whether it returned a page of results.
	Success bool `json:"success,omitempty"`
	// Organic results it returned.
	Results int `json:"results,omitempty"`
	// Why it failed, when it did: `captcha`, `route_unavailable`, ...
	Verdict string `json:"verdict,omitempty"`
	// Physical attempts it took.
	Attempts int `json:"attempts,omitempty"`
	// How long it took, in milliseconds.
	DurationMS int `json:"duration_ms,omitempty"`
	// Bytes received from Google for it.
	BandwidthBytes int `json:"bandwidth_bytes,omitempty"`
	// The results page it asked for, from 1 (`start` 0 is page 1, 10 page 2).
	Page int `json:"page,omitempty"`
	// The country it asked Google for (`gl`), lower case; null when none was set.
	GL string `json:"gl,omitempty"`
	// The language it asked Google for (`hl`); null when none was set.
	HL string `json:"hl,omitempty"`
}

// SearchInformation
type SearchInformation struct {
	QueryDisplayed      string `json:"query_displayed,omitempty"`
	TotalResults        int    `json:"total_results,omitempty"`
	OrganicResultsState string `json:"organic_results_state,omitempty"`
	AIState             string `json:"ai_state,omitempty"`
}

// SearchMetadata
type SearchMetadata struct {
	ID             string  `json:"id,omitempty"`
	Status         string  `json:"status,omitempty"`
	Verdict        string  `json:"verdict,omitempty"`
	TotalTimeTaken float64 `json:"total_time_taken,omitempty"`
	// True when the answer is a search with the same parameters answered moments before, served again
	// rather than asked of Google once more. `id` and `total_time_taken` are that search's.
	Cached bool `json:"cached,omitempty"`
	// How many results still lead through Google's `/goto` link: pass the search's `id` to `POST
	// /v1/resolve` for their addresses. Absent when every result has its address.
	LinksPending int `json:"links_pending,omitempty"`
	// Seconds after the search from which `POST /v1/resolve` answers with the addresses rather than
	// `pending`. Present with `links_pending`.
	ResolveAfter int `json:"resolve_after,omitempty"`
}

// SearchParameters
type SearchParameters struct {
	Engine string `json:"engine,omitempty"`
	Q      string `json:"q,omitempty"`
	GL     string `json:"gl,omitempty"`
	HL     string `json:"hl,omitempty"`
	// The device the page was asked as, when the request named one.
	Device string `json:"device,omitempty"`
	// The safe-search level, when the request asked for one.
	Safe string `json:"safe,omitempty"`
	// The time window, when the request asked for one.
	TimeRange string `json:"time_range,omitempty"`
	// The place searched from, as the request named it.
	UULE string `json:"uule,omitempty"`
	// The offset the page was asked for: 0 is the first page.
	Start int `json:"start,omitempty"`
	// The caller's own URL the page was asked for by, when it sent one.
	URL string `json:"url,omitempty"`
}

// Shaped after the block layout callers already know from comparable SERP APIs.
//
// Blocks Google did not put on the page are omitted rather than returned empty, so a caller can
// tell "not present" from "present and empty".
type SearchResponse struct {
	SearchMetadata    *SearchMetadata           `json:"search_metadata,omitempty"`
	SearchParameters  *SearchParameters         `json:"search_parameters,omitempty"`
	SearchInformation *SearchInformation        `json:"search_information,omitempty"`
	OrganicResults    []OrganicResult           `json:"organic_results,omitempty"`
	OrganicSuccess    bool                      `json:"organic_success,omitempty"`
	Pagination        *Pagination               `json:"pagination,omitempty"`
	KnowledgeGraph    *KnowledgeGraphResponse   `json:"knowledge_graph,omitempty"`
	AIOverview        *AIOverviewResponse       `json:"ai_overview,omitempty"`
	RelatedQuestions  []RelatedQuestionResponse `json:"related_questions,omitempty"`
	RelatedSearches   []RelatedSearchResponse   `json:"related_searches,omitempty"`
	LocalResults      []LocalResultResponse     `json:"local_results,omitempty"`
	Ads               []AdResponse              `json:"ads,omitempty"`
	// The page the results were read from, as it was fetched. Only for `format: "both"`.
	HTML  string `json:"html,omitempty"`
	Error string `json:"error,omitempty"`
}

// A `503`. `retry_after` is there only when the process had no free search slot: nothing was started
// or stored.
type ServiceUnavailable struct {
	Detail string `json:"detail,omitempty"`
	// Seconds to wait before sending the same request again; the `Retry-After` header.
	RetryAfter int `json:"retry_after,omitempty"`
}

// TabPagination
type TabPagination struct {
	// The page this is, from 1.
	Current int `json:"current,omitempty"`
	// The `start` of the next page; absent when this page was not a full one.
	NextStart int `json:"next_start,omitempty"`
}

// TierLimitsNow
type TierLimitsNow struct {
	Concurrency *ConcurrencyNow `json:"concurrency,omitempty"`
	Rate        *RateNow        `json:"rate,omitempty"`
}

// UsageResponse
type UsageResponse struct {
	// Searches made.
	Searches int `json:"searches,omitempty"`
	// Searches that returned a page of results.
	Succeeded int `json:"succeeded,omitempty"`
	// Searches that returned no results: CAPTCHA, no profile, timeout.
	Failed int `json:"failed,omitempty"`
	// succeeded / searches, 0 to 1; null without searches.
	SuccessRate float64 `json:"success_rate,omitempty"`
	// Credits those searches cost: each one that succeeded, its endpoint's number.
	Credits int `json:"credits,omitempty"`
	// Physical attempts behind those searches, retries included.
	Attempts int `json:"attempts,omitempty"`
	// Bytes received from Google for them.
	BandwidthBytes int `json:"bandwidth_bytes,omitempty"`
	// The period the figures cover, as it was resolved. A day older than the journal is kept as one total:
	// it counts whole in the period that holds its 00:00 UTC, so a period with its edges at midnight is
	// exact.
	Period map[string]any `json:"period,omitempty"`
	// Requests, successes and credits per product, for the days the journal still holds: an older day is
	// kept per tier only.
	Products []ProductFigures `json:"products,omitempty"`
	// The same figures per tier, as `/v1/limits` names the tiers.
	Tiers map[string]Figures `json:"tiers,omitempty"`
	// The same figures per key of the client; an idle key has zeros.
	Keys []KeyFigures `json:"keys,omitempty"`
}

// ValidationError
type ValidationError struct {
	Loc   []any          `json:"loc,omitempty"`
	Msg   string         `json:"msg,omitempty"`
	Type  string         `json:"type,omitempty"`
	Input any            `json:"input,omitempty"`
	Ctx   map[string]any `json:"ctx,omitempty"`
}

// VideoItem
type VideoItem struct {
	// The video's place on the page, from 1.
	Position int    `json:"position,omitempty"`
	Title    string `json:"title,omitempty"`
	// Where the video is: its own address on its platform.
	Link string `json:"link,omitempty"`
	// The platform, as Google names it ("YouTube").
	Source string `json:"source,omitempty"`
	// Who published it there.
	Channel string `json:"channel,omitempty"`
	// How long ago, as Google words it ("16 hours ago").
	Date string `json:"date,omitempty"`
	// Its length as the page shows it ("11:10").
	Duration string `json:"duration,omitempty"`
	// The video's description as the page shows it.
	Snippet string `json:"snippet,omitempty"`
	// The platform's own id of the video, where given.
	VideoID string `json:"video_id,omitempty"`
}

// VideosParameters
type VideosParameters struct {
	Engine string `json:"engine,omitempty"`
	Q      string `json:"q,omitempty"`
	GL     string `json:"gl,omitempty"`
	HL     string `json:"hl,omitempty"`
	// The time window, when the request asked for one.
	TimeRange string `json:"time_range,omitempty"`
	// The safe-search level, when the request asked for one.
	Safe string `json:"safe,omitempty"`
	// The offset the page was asked for: 0 is the first page.
	Start int `json:"start,omitempty"`
}

// What a caller may ask of Google Videos.
type VideosSearchRequest struct {
	// What to look for.
	Query string `json:"query,omitempty"`
	// The country the results are for (`gl`), two letters.
	Country string `json:"country,omitempty"`
	// The page's language (`hl`).
	Locale string `json:"locale,omitempty"`
	// Only results from the past day, week, month or year. Omitted: any time.
	TimeRange string `json:"time_range,omitempty"`
	// Safe search. Omitted or `off`: unfiltered.
	Safe string `json:"safe,omitempty"`
	// What an answered request returns. `json`: the results. `html`: Google's page itself as `text/html`,
	// with the request's id and verdict in the `X-Search-Id` and `X-Verdict` headers. `both`: the results
	// with the page added as `html`. The page comes only with the request that asked Google: it is not
	// stored, so a repeated `request_id` is answered without it (`both`) or refused with 409 (`html`).
	Format string `json:"format,omitempty"`
	// How many times Google is asked at most, each through another session.
	MaxAttempts int `json:"max_attempts,omitempty"`
	// Your id for this request. Sent again for the same request it is answered from what is stored; sent
	// again for a different one (another query, another parameter, another endpoint) it is refused with
	// 409. Use a new one for every page.
	RequestID string `json:"request_id,omitempty"`
	// Offset of the first result: 0 or omitted is the first page, 10 the second. Each page is a request of
	// its own; the answer's `pagination.next_start` is the value for the next one.
	Start int `json:"start,omitempty"`
}

// VideosSearchResponse
type VideosSearchResponse struct {
	SearchMetadata   *PageMetadata     `json:"search_metadata,omitempty"`
	SearchParameters *VideosParameters `json:"search_parameters,omitempty"`
	VideoResults     []VideoItem       `json:"video_results,omitempty"`
	Pagination       *TabPagination    `json:"pagination,omitempty"`
	// Google's page, for `format: "both"`.
	HTML string `json:"html,omitempty"`
}
