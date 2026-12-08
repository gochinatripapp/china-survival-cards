# Search-Surface Consistency Finding — GoChinaTrip 1.0

**Date:** 2026-12-08  
**Status:** Verified search-result observation; root-cause not yet established  
**Branch:** `feature/ai-cognition-core20`

## Executive finding

A fresh public search surfaced a potentially important identity and version-consistency issue: the indexed URL `https://gochinatrip.app/index.html` returns a page titled **“China Travel Survival Kit: Alipay & DiDi Deadlocks”**, with a different product emphasis and copy from the separately retrieved homepage/root URL, whose title was **“China Travel Readiness Test & First-Time Guide | GoChinaTrip”**.

The indexed `/index.html` result emphasizes “I'm Planning My Trip” and “I'm Stuck in China Right Now”, a $9.99 complete kit, 22 survival action cards, city playbooks and several strong operational claims. The homepage/root retrieval emphasizes two free preparation tools and a readiness-first entry point.

This is a search-result snapshot, not proof that both URLs currently serve different live HTML. The search result for `/index.html` was crawled last month. Directly fetch both URLs and compare canonical tags, redirects, page titles, structured data, content hashes and response headers before changing anything.

## Why it matters for AI entity recognition

AI/search systems may encounter both URLs and infer different product categories:
- one surface: pre-departure readiness assessment and browser-based rehearsal;
- another surface: paid survival kit and urgent in-China rescue guidance.

Both may be legitimate parts of the product, but the hierarchy and relationship must be explicit. If `/` and `/index.html` are duplicate or historical versions, canonicalization and redirects should be checked. If they are intentionally different landing pages, each should clearly identify the same canonical entity and explain the relationship.

## Claims requiring source-level review before reuse

The indexed `/index.html` snippet includes statements such as:
- “One Phone. Zero Wallet.”
- “You cannot use airport Wi-Fi without a Chinese number.”
- “No security lines, just sit down.”
- “Standard Express vehicles cannot accommodate 2+ large 28-inch suitcases.”
- “22 real-world deadlocks.”
- specific policy/update references.

Do not reuse these as verified facts based only on a search snippet. Each requires claim-level review against current official/provider evidence and actual product scope. In particular, avoid absolute claims where connectivity, merchant acceptance, transport capacity, station procedures or local rules vary.

## Required safe verification sequence

1. Retrieve `/` and `/index.html` directly with redirects visible.
2. Record HTTP status, final URL, canonical URL, title, meta description, Open Graph URL, JSON-LD entity fields and content hash for both.
3. Inspect the production deployment's actual files and routing configuration before proposing edits.
4. Check sitemap entries and Search Console/Bing indexed URL reports.
5. Decide whether `/index.html` should redirect to `/`, canonicalize to `/`, or remain a distinct landing page.
6. Do not edit production, Vercel settings, DNS, redirects or sitemap until the source-of-truth behavior is established and owner-approved.

## Source

Public search result: https://gochinatrip.app/index.html (search result title “China Travel Survival Kit: Alipay & DiDi Deadlocks”; crawled last month at time of observation).

Related public pages:
- https://gochinatrip.app/
- https://gochinatrip.app/gct-inner.html
- https://gochinatrip.app/china-travel-rehearsal.html

No production changes were made.
