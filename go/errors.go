package scrapebeaver

import (
	"errors"
	"fmt"
	"strings"
)

// Kinds of failure, for errors.Is:
//
//	if errors.Is(err, scrapebeaver.ErrInsufficientCredits) { ... }
var (
	// ErrAuthentication: 401 or 403, the key is missing, wrong or revoked.
	ErrAuthentication = errors.New("scrapebeaver: authentication failed")
	// ErrInsufficientCredits: 402, the account's credits are used. Waiting does not help.
	ErrInsufficientCredits = errors.New("scrapebeaver: credits used")
	// ErrRateLimited: 429, one of the account's limits (see APIError.Limit).
	ErrRateLimited = errors.New("scrapebeaver: rate limited")
	// ErrConflict: 409, the request_id or Idempotency-Key was used for another request, its first request
	// is still running, or an LLM task that has finished was asked to cancel.
	ErrConflict = errors.New("scrapebeaver: request_id conflict")
	// ErrInvalidRequest: 400, 404 or 422, the request itself is wrong.
	ErrInvalidRequest = errors.New("scrapebeaver: invalid request")
	// ErrSearchFailed: 502, Google was asked and the page did not come. Not billed.
	ErrSearchFailed = errors.New("scrapebeaver: search failed")
	// ErrServiceUnavailable: 503, no capacity.
	ErrServiceUnavailable = errors.New("scrapebeaver: service unavailable")
	// ErrConnection: no answer came (network error or timeout).
	ErrConnection = errors.New("scrapebeaver: connection failed")
)

// APIError is an answer of the API other than a success.
type APIError struct {
	// StatusCode is the HTTP status.
	StatusCode int
	// Detail is the API's message.
	Detail string
	// Code is the error's code where the API gives one (the LLM API: insufficient_credits, rate_limited …).
	Code string
	// Body is the raw answer.
	Body []byte
	// RequestID is the request_id the search was sent with, or the LLM task's Idempotency-Key.
	RequestID string

	// Limit is concurrency, rate or monthly (429), or credits (402).
	Limit string
	// Allowed is the limit's value (429).
	Allowed int
	// RetryAfter is how many seconds to wait before sending the request again (429, 503), 0 if none.
	RetryAfter int
	// Balance is the credits left (402).
	Balance int
	// Verdict says what came instead of Google's page (502).
	Verdict string
	// Errors lists what is wrong with the request (422).
	Errors []ValidationError
}

func (e *APIError) Error() string {
	msg := e.Detail
	if len(e.Errors) > 0 {
		parts := make([]string, 0, len(e.Errors))
		for _, v := range e.Errors {
			loc := make([]string, 0, len(v.Loc))
			for i, l := range v.Loc {
				if i > 0 {
					loc = append(loc, fmt.Sprint(l))
				}
			}
			parts = append(parts, strings.Join(loc, ".")+": "+v.Msg)
		}
		msg = "invalid request: " + strings.Join(parts, "; ")
	}
	if e.StatusCode == 502 {
		msg = fmt.Sprintf("Google did not return the page (%s); not billed", orDefault(e.Verdict, "no verdict"))
	}
	return fmt.Sprintf("scrapebeaver: %d %s", e.StatusCode, orDefault(msg, "error"))
}

// Is lets errors.Is match an APIError against the Err* kinds.
func (e *APIError) Is(target error) bool {
	switch e.StatusCode {
	case 401, 403:
		return target == ErrAuthentication
	case 402:
		return target == ErrInsufficientCredits
	case 429:
		return target == ErrRateLimited
	case 409:
		return target == ErrConflict
	case 400, 404, 422:
		return target == ErrInvalidRequest
	case 502:
		return target == ErrSearchFailed
	case 503:
		return target == ErrServiceUnavailable
	}
	return false
}

func orDefault(s, fallback string) string {
	if s == "" {
		return fallback
	}
	return s
}
