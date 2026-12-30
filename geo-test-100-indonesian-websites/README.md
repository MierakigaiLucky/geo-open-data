# GEO and SEO test of 100 Indonesian company websites

Study by Lucky Surya Haryadi (ORCID [0000-0001-9858-4929](https://orcid.org/0000-0001-9858-4929)), Mierakigai, Bandung.
Tested on 26 December 2026. Version 1.

**A newer version exists:** version 2 tests 1,379 websites in 46 trades (29 December 2026). Folder [`geo-test-1379-indonesian-websites`](../geo-test-1379-indonesian-websites), https://doi.org/10.5281/zenodo.25776432. The file and the numbers below are version 1, unchanged.

**Question:** which SEO and GEO (Generative Engine Optimization) mistakes are most common on Indonesian company websites?

## File
`geo_test_100_websites_v1.csv`: 100 websites, one per row, 63 columns. Company names and addresses are left out; the numbers W001 to W100 were drawn at random.

## Columns
| Columns | Meaning |
|---|---|
| `website`, `trade` | Random number and one of five B2B trades, 20 websites each |
| `pages_read`, `content_pages` | Pages read (at most 25) and pages with at least 300 words, home page not counted |
| `geo_score`, `seo_score` | Scores from 0 to 100 |
| `ai_agent_list_of_10` | How many of ten things an AI agent needs are present |
| `phone_or_whatsapp_link` | 1 = there is a phone or WhatsApp link |
| `seo_...`, `geo_...` | Result of one check: 1 = fine on every page read, 0 = missing on every page, in between = share of the pages where it is fine, empty = does not apply |
| `agent_...` | 1 = present, 0 = not found |
| `geo_has_content_pages` | 1 = the website has at least one content page |

## Main numbers
- 2,126 pages read. Median GEO score 79, median SEO score 94.
- SEO score of 90 or more: 68 websites. GEO score of 90 or more: 8 websites.
- 85 of the 91 websites with content pages show no quote from a named person on at least half of the content pages read.

## Method
Sample: company websites that ChatGPT cited or Google Indonesia showed on its first page for the buyer questions of the [ChatGPT citation study](https://luckyharyadi.com/id/insight/sumber-chatgpt/), ordered by number of appearances, the first 20 per trade. The rule was fixed before the first test. Clients, foreign companies, directories, media and unreachable websites were left out.
Test: the [GEO test of luckyharyadi.com](https://luckyharyadi.com/id/tools/cek-website/), 54 checks. Three content checks (quotes, sources, numbers) follow Aggarwal et al. (2024), https://doi.org/10.1145/3637528.3671900.

## Limits
- The websites already appear on Google or in ChatGPT answers, so they are not average websites.
- One test on one day. The test notes whether something is present, not how good it is.
- The quote finding is an upper bound: one of eight re-read websites had a testimonial without quotation marks.
- Five B2B trades; online shops and restaurants are not covered.

## Licence and citation
Creative Commons Attribution 4.0 International (CC BY 4.0).

Haryadi, L. S. (2026). *GEO and SEO test of 100 Indonesian company websites* (Version 1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25664354

Article in Indonesian: https://luckyharyadi.com/id/insight/kesalahan-seo-geo-website/
