# Cloudflare Free plan limits vs. the grocery value app (as of 2026-12-23)

Scope: developers.cloudflare.com pages only. Numbers are quoted from the pages (opened via WebFetch, so the wording is a summarizer's extraction, not a raw copy). Page "last updated" = `dateModified` from page metadata unless noted. No capacity estimates.

## Compute

| Product | Free limit (quoted) | Over-limit behaviour | Source (opened) | Updated |
|---|---|---|---|---|
| Workers requests | "100,000/day", resets midnight UTC | Error 1027; fail-open bypasses Worker, fail-closed returns 1027 page | https://developers.cloudflare.com/workers/platform/limits/ | 2026-12-22 |
| Workers CPU time | "10 ms" per HTTP request; "10 ms" per Cron Trigger | Error 1102 "Worker exceeded resource limits" | same | 2026-12-22 |
| Cron Triggers | "5" per account | not stated | same | 2026-12-22 |
| Subrequests | "50" per invocation (external); "1,000" to internal services | not stated | same; Workflows page confirms 50/1,000 | 2026-12-22 |
| Worker size | "64 MiB" uncompressed | not stated | same | 2026-12-22 |
| Static assets | 20,000 files per Worker version; 25 MiB per file; _redirects 2,100 total (2,000 static + 100 dynamic) | not stated | same | 2026-12-22 |
| Vars/secrets | 64 per Worker; 5 KB per variable | not stated | same | 2026-12-22 |
| Workers Free scope | "limited usage of Workers, Pages Functions, Workers KV and Hyperdrive" | n/a | https://developers.cloudflare.com/workers/platform/pricing/ | 2026-12-21 |

## Pages

| Limit | Free (quoted) | Source | Updated |
|---|---|---|---|
| Builds | 500 per month, 1 at a time | https://developers.cloudflare.com/pages/platform/limits/ | 2026-11-28 |
| Files | up to 20,000 per site | same | 2026-11-28 |
| File size | 25 MiB per asset (page gives no Free-specific figure) | same | 2026-11-28 |
| Projects | 100 per account, "not routinely increased" | same | 2026-11-28 |
| Custom domains | 100 per project | same | 2026-11-28 |
| Bandwidth / requests | not listed on page; Pages Functions requests count toward Workers quota | same | 2026-11-28 |

## Storage and data

| Product | Free limit (quoted) | Over-limit behaviour | Source | Updated |
|---|---|---|---|---|
| D1 rows read | "5 million / day" | not stated on limits page | https://developers.cloudflare.com/d1/platform/pricing/ | 2026-10-30 |
| D1 rows written | "100,000 / day" | not stated | same | 2026-10-30 |
| D1 storage per database | 500 MB (Free) vs 10 GB (Paid) | errors per D1 error list | https://developers.cloudflare.com/d1/platform/limits/ | 2026-11-30 |
| D1 total storage per account | "5 GB (total)" | errors | pricing + limits pages | 2026-10-30 / 2026-11-30 |
| D1 databases | 10 | not stated | limits page | 2026-11-30 |
| D1 per-invocation queries | 50 | "Too many API requests by single Worker invocation" | limits page | 2026-11-30 |
| D1 Time Travel | 7 days | n/a | limits page | 2026-11-30 |
| KV reads | 100,000 per day | not stated (points to pricing page) | https://developers.cloudflare.com/kv/platform/limits/ | 2026-10-30 |
| KV writes (different keys) | 1,000 per day | not stated | same | 2026-10-30 |
| KV writes (same key) | 1 per second | HTTP 429 implied, not stated | same | 2026-10-30 |
| KV deletes / lists | not listed | n/a | same | 2026-10-30 |
| KV storage | 1 GB per namespace; 1 GB per account | not stated | same | 2026-10-30 |
| KV namespaces | 1,000 per account | not stated | same | 2026-10-30 |
| KV key / value size | 512 B key; 25 MiB value; 1,024 B metadata | not stated | same | 2026-10-30 |
| KV ops per invocation | 1,000 | not stated | same | 2026-10-30 |
| R2 storage | 10 GB-month per month (Standard only, not IA) | not stated | https://developers.cloudflare.com/r2/pricing/ | 2026-12-15 |
| R2 Class A ops | 1 million per month | not stated | same | 2026-12-15 |
| R2 Class B ops | 10 million per month | not stated | same | 2026-12-15 |
| R2 egress | "Free" (no egress charge via Workers API, S3 API or r2.dev) | n/a | same | 2026-12-15 |
| R2 payment card | not stated on pricing or Workers pricing pages; the R2 limits page does not mention Free accounts | n/a | https://developers.cloudflare.com/r2/platform/limits/ | 2026-12-15 |
| R2 general limits (all accounts) | max object 5 TiB; single-part upload 5 GiB; 50 bucket ops/s per bucket; same-key writes 1/s (HTTP 429) | HTTP 429 | r2/platform/limits | 2026-12-15 |

## Queues, Durable Objects, Workflows

| Product | Free limit (quoted) | Over-limit behaviour | Source | Updated |
|---|---|---|---|---|
| Queues operations | "10,000 operations/day included"; no paid plan needed for free tier | paid plan needed beyond allowance | https://developers.cloudflare.com/queues/platform/pricing/ | 2026-10-30 |
| Queues storage / retention | queue cap 10,000 per account; retention 24 h, non-configurable | n/a | same | 2026-10-30 |
| Durable Objects requests | 100,000 per day | errors may occur | https://developers.cloudflare.com/durable-objects/platform/pricing/ | 2026-12-11 |
| Durable Objects duration | 13,000 GB-s per day | errors may occur | same | 2026-12-11 |
| Durable Objects rows | 5 million read/day; 100,000 written/day | errors may occur | same | 2026-12-11 |
| Durable Objects storage | 5 GB total | errors may occur | same | 2026-12-11 |
| Durable Objects type | SQLite-backed only on Free; KV-backed needs Paid | n/a | same | 2026-12-11 |
| Workflows concurrent instances | 100 per account | not stated | https://developers.cloudflare.com/workflows/reference/limits/ | 2026-12-21 |
| Workflows steps | 1,024 per workflow; 10 ms CPU per step; unlimited wall-clock per step | not stated | same | 2026-12-21 |
| Workflows state | 100 MB per instance; retained 3 days on Free | not stated | same | 2026-12-21 |
| Workflows executions | 100,000 per day; 100 instances created/s; 100,000 queued | not stated | same | 2026-12-21 |
| Workflows scripts | 100 per account | not stated | same | 2026-12-21 |

## AI, security, edge services

| Product | Free limit (quoted) | Over-limit behaviour | Source | Updated |
|---|---|---|---|---|
| Workers AI | "10,000 Neurons per day at no charge"; resets 00:00 UTC | not stated | https://developers.cloudflare.com/workers-ai/platform/pricing/ | 2026-12-14 |
| Workers AI vision | Only text-from-image model found in pricing table: @cf/meta/llama-3.2-11b-vision-instruct (4,410 neurons per M input tokens; 61,493 per M output tokens). Free eligibility inferred from absence of paid-only flag, NOT confirmed | not stated | same | 2026-12-14 |
| Turnstile | up to 20 widgets per account; 10 hostnames per widget; unlimited challenges; analytics lookback 7 days | not stated | https://developers.cloudflare.com/turnstile/plans/ | 2026-12-01 |
| Rate limiting rules | 1 rule; counting period 10 s; count per IP; mitigation timeout 10 s; fields: Path, Verified Bot | not stated | https://developers.cloudflare.com/waf/rate-limiting-rules/ | 2026-12-18 |
| Access (Zero Trust) | Free-plan user limit NOT FOUND on policies page (page has no plan info) | n/a | https://developers.cloudflare.com/cloudflare-one/policies/access/ | 2026-11-17 |
| Browser Rendering (now "Browser Run") | 10 minutes browser time per day; 3 concurrent sessions; 1 new browser per 20 s; 60 s inactivity timeout; Quick Actions 1 request per 10 s; /crawl 5 jobs per day, max 100 pages per job | not stated | https://developers.cloudflare.com/browser-rendering/limits/ | 2026-12-10 |

## Relevance notes (facts only)

- Free Workers requests/CPU, D1 rows and KV reads/writes are all daily caps; the Workers error 1027 and 1102 behaviours are the only over-limit behaviours stated on the pages for Workers.
- Most products list no over-limit behaviour explicitly; the pages say to check the error list or the dashboard.
- The Workers Free plan, Pages Free and R2 free tier do not mention a credit card requirement in the pages I opened; this is "not stated", not "not required".

## Gaps and doubts

- Access free-plan user limit: not found. The page checked does not cover plans. Another page (Zero Trust pricing) would be needed; not opened.
- Payment card for R2 / Workers Free: not stated on any page opened. Support troubleshooting page checked; no statement. Not confirmed either way.
- D1 over-limit consequence on free: the limits page only says "errors"; not quantified.
- KV over-limit behaviour: not stated (page points to pricing).
- Workers AI vision model free eligibility: inferred, not confirmed on the page.
- Pages bandwidth and request caps on Free: not listed.
- Figures come from WebFetch summaries (a small model extracts the text); they were not checked against raw page HTML. Spot-check before relying on exact numbers.
- Browser Rendering was renamed "Browser Run" on the page; limits may be under a new URL.
- Rate limiting: free rule count and period are from the availability table as extracted.

## Search log

No WebSearch queries were run. All facts come from opening these developers.cloudflare.com pages with WebFetch:
- /workers/platform/limits/, /workers/platform/pricing/
- /pages/platform/limits/
- /d1/platform/limits/, /d1/platform/pricing/
- /kv/platform/limits/
- /r2/pricing/, /r2/platform/limits/
- /queues/platform/pricing/
- /durable-objects/platform/pricing/
- /workers-ai/platform/pricing/
- /turnstile/plans/
- /waf/rate-limiting-rules/
- /cloudflare-one/policies/access/
- /browser-rendering/limits/
- /workflows/reference/limits/
- /support/troubleshooting/general-troubleshooting/
