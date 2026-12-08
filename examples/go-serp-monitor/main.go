// Command serp-monitor searches Google for several queries at once and reports, for each, the top
// results, whether Google showed an AI Overview, and which sites it cites. Built on the
// ScrapeBeaver Go SDK.
//
//	go get github.com/scrapebeaver/scrapebeaver-sdks/go
//	export SCRAPEBEAVER_API_KEY=your_api_key
//	go run . -country US "best crm" "project management software"
package main

import (
	"context"
	"errors"
	"flag"
	"fmt"
	"log"
	"os"
	"strings"
	"sync"
	"time"

	scrapebeaver "github.com/scrapebeaver/scrapebeaver-sdks/go"
)

func main() {
	country := flag.String("country", "US", "two-letter country code")
	top := flag.Int("top", 3, "results to show per query")
	flag.Parse()
	queries := flag.Args()
	if len(queries) == 0 {
		fmt.Fprintln(os.Stderr, `usage: serp-monitor [-country US] "query" ["query" ...]`)
		os.Exit(2)
	}

	client, err := scrapebeaver.NewClient()
	if err != nil {
		log.Fatal(err)
	}
	ctx, cancel := context.WithTimeout(context.Background(), 3*time.Minute)
	defer cancel()

	reports := make([]string, len(queries))
	var wg sync.WaitGroup
	for i, q := range queries {
		wg.Add(1)
		go func() {
			defer wg.Done()
			reports[i] = report(ctx, client, q, *country, *top)
		}()
	}
	wg.Wait()
	fmt.Println(strings.Join(reports, "\n"))

	if limits, err := client.Limits(ctx); err == nil {
		fmt.Printf("limits enforced: %v\n", limits.Enforced)
	}
}

func report(ctx context.Context, client *scrapebeaver.Client, query, country string, top int) string {
	page, err := client.Search(ctx, scrapebeaver.SearchParams{Query: query, Country: country, AIOverview: true})
	switch {
	case errors.Is(err, scrapebeaver.ErrInsufficientCredits):
		return fmt.Sprintf("%q: out of credits", query)
	case errors.Is(err, scrapebeaver.ErrSearchFailed):
		return fmt.Sprintf("%q: Google did not answer (%s); not billed", query, page.SearchMetadata.Verdict)
	case err != nil:
		return fmt.Sprintf("%q: %v", query, err)
	case !page.OrganicSuccess:
		return fmt.Sprintf("%q: no results (%s)", query, page.SearchMetadata.Verdict)
	}

	var b strings.Builder
	fmt.Fprintf(&b, "%q\n", query)
	for i, r := range page.OrganicResults {
		if i == top {
			break
		}
		fmt.Fprintf(&b, "  %d. %s\n     %s\n", r.Position, r.Title, r.Link)
	}
	if page.AIOverview != nil {
		sites := make([]string, 0, len(page.AIOverview.Sources))
		for _, s := range page.AIOverview.Sources {
			sites = append(sites, s.Link)
		}
		fmt.Fprintf(&b, "  AI Overview: yes, cites %d pages %v\n", len(sites), sites)
	} else {
		b.WriteString("  AI Overview: no\n")
	}
	return b.String()
}
