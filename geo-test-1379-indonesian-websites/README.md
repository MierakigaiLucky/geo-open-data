# GEO and SEO test of 1,379 Indonesian company websites

Study by Lucky Surya Haryadi (ORCID [0000-0001-9858-4929](https://orcid.org/0000-0001-9858-4929)), Mierakigai, Bandung.
Tested on 29 December 2026. Version 2. Version 1 (100 websites, tested on 26 December 2026) stays available: https://doi.org/10.5281/zenodo.25664354

**Question:** which SEO and GEO (Generative Engine Optimization) mistakes are most common on Indonesian company websites?

## Files
- `geo_test_1379_websites_v2.csv`: 1,379 websites, one per row, 66 columns. Company names and addresses are left out; the numbers W0001 to W1379 were drawn at random and are not the numbers of version 1.
- `geo_test_trades_v2.csv`: the 46 trades, one per row.

## Columns of `geo_test_1379_websites_v2.csv`
| Columns | Meaning |
|---|---|
| `website`, `trade`, `kind_of_trade` | Random number, one of 46 B2B trades, and whether the trade sells goods or services |
| `in_version_1` | 1 = one of the 100 websites of version 1, tested again on 29 December 2026 |
| `pages_read`, `content_pages` | Pages read (at most 25) and pages with at least 300 words, home page not counted |
| `geo_score`, `seo_score` | Scores from 0 to 100 |
| `seo_score_limit` | Empty for most websites. 60 = the home page shows almost no text before scripts run; 30 = the home page is shut out of search results. The test limits the SEO score to that value |
| `ai_agent_list_of_10` | How many of ten things an AI agent needs are present |
| `phone_or_whatsapp_link` | 1 = there is a phone or WhatsApp link |
| `seo_...`, `geo_...` | Result of one check: 1 = fine on every page read, 0 = missing on every page, in between = share of the pages where it is fine, empty = does not apply |
| `agent_...` | 1 = present, 0 = not found |
| `geo_has_content_pages` | 1 = the website has at least one content page |

All columns of version 1 are there, with the same names and in the same order; `kind_of_trade`, `in_version_1` and `seo_score_limit` are new.

## Main numbers
- 1,423 websites in the sample. The test read 1,379 of them (27,416 pages); 44 could not be read.
- Median GEO score 77, median SEO score 90.
- SEO score of 90 or more: 747 websites (54.2%). GEO score of 90 or more: 63 websites (4.6%).
- 1,149 of the 1,226 websites with content pages (93.7%) show no quote from a named person on at least half of the content pages read. No link to an outside source: 770 of 1,226 (62.8%).
- The 100 websites of version 1, tested again: SEO score of 90 or more on 68, GEO score of 90 or more on 8, the same counts as in version 1.

## Method
Sample: company websites that ChatGPT cited or Google Indonesia showed on its first page for buyer questions. Version 1 took the first 20 per trade in five trades. Version 2 keeps those 100 and adds:
- the other 71 qualifying websites of the same five trades;
- 66 websites in three more trades of the [ChatGPT citation study](https://luckyharyadi.com/id/insight/sumber-chatgpt/);
- 1,186 websites in 38 further B2B trades, 19 that sell goods and 19 that sell services. Seven buyer questions per trade were fixed first; the websites are those that Google Indonesia showed on its first page for them on 29 December 2026. ChatGPT answers were not collected for these trades.

Left out, as in version 1: clients and prospects of Mierakigai, foreign companies, websites that do not sell the trade's product or service (directories, media, marketplaces, banks, universities, government offices, other trades) and websites without a working address of their own. A company counts once.
The sorting was done with an AI assistant (Claude, Anthropic), which read each website's home page and its Google result against these rules; every decision is recorded with its reason. A second, independent AI reading judged 150 of the decisions without seeing them and agreed on 134 (89%, Cohen's kappa 0.78). All 16 differences were websites the first reading had left out, so the 240 decisions of that kind were looked at again and 41 websites were let in.

Test: the [GEO test of luckyharyadi.com](https://luckyharyadi.com/id/tools/cek-website/), 54 checks, the same code as in version 1. All 1,423 websites were tested in one run on 29 December 2026, in random order. A website the test could not read was tried again, up to four times in all. Three content checks (quotes, sources, numbers) follow Aggarwal et al. (2024), https://doi.org/10.1145/3637528.3671900.

## Limits
- The websites already appear on Google or in ChatGPT answers, so they are not average websites.
- 44 websites (3.1%) refused the test's connection or made it fail. Several are large companies. They are in no number above.
- One test on one day. The test notes whether something is present, not how good it is.
- The SEO score includes how fast the server answers, measured from a server in Europe at the time of the test. Without that one check, 895 websites (64.9%) have an SEO score of 90 or more. The GEO score does not use it.
- 231 websites were tested on two days. The GEO score was the same on 195 of them and within two points on 222. Thirteen crossed the SEO line of 90 (four up, nine down).
- 37 websites show almost no text on the home page before scripts run, and five shut their home page out of search results. The test limits their SEO score (`seo_score_limit`); they are counted as results.
- The sorting into company website or not was done by AI and checked on a sample by a second AI reading. No person re-read each decision.
- The quote finding is an upper bound: in version 1, one of eight re-read websites had a testimonial without quotation marks. That check was not repeated for version 2.
- 46 B2B trades with 9 to 50 websites each; online shops and restaurants are not covered.

## Licence and citation
Creative Commons Attribution 4.0 International (CC BY 4.0).

Haryadi, L. S. (2026). *GEO and SEO test of 1,379 Indonesian company websites* (Version 2.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25776432

Article in Indonesian: https://luckyharyadi.com/id/insight/kesalahan-seo-geo-website/
