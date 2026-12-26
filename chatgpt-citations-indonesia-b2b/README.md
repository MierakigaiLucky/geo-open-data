# ChatGPT citations for Indonesian B2B buyer questions

Pilot study by Lucky Surya Haryadi (ORCID [0000-0001-9858-4929](https://orcid.org/0000-0001-9858-4929)), Mierakigai, Bandung.
Collected on 11 and 12 December 2026. Version 1.

**Question:** which websites does ChatGPT cite when an Indonesian company learns about a problem and when it chooses a vendor?

## Files
| File | Contents |
|---|---|
| `chatgpt_citations_v1.csv` | 289 citations in 36 ChatGPT answers, one citation per row |
| `cited_page_types_v1.csv` | The kind of page for 183 citations of company websites at the vendor-choosing stage |

## Columns of `chatgpt_citations_v1.csv`
| Column | Meaning |
|---|---|
| `answer` | Number of the ChatGPT answer, 1 to 36 |
| `trade` | One of eight B2B trades |
| `stage` | Buyer stage: Learning, Choosing, Comparing or Checking |
| `language` | Language of the question: Indonesian or English |
| `chatgpt_plan` | Free or Business |
| `question` | The question as it was asked |
| `order` | Position of the citation in the answer; 0 when the answer cites nothing |
| `website` | Cited website |
| `kind` | Company, Regulator, Directory, Specialist site, Certification, Association, Media or Community |
| `page` | Address of the cited page |

The file has 291 rows: 289 citations and two answers without any citation (`no website cited`).

## Main numbers
- Choosing a vendor: 185 of 219 citations (84.5%) lead to company websites, in 23 answers.
- Learning about a problem: 35 of 54 citations (64.8%) lead to regulators, in 10 answers.

## Method
ChatGPT with web search, personalisation switched off. Every cited address was recorded and sorted by kind of website.

## Limits
- Pilot study with a small number of answers. ChatGPT answers change from one conversation to the next.
- The questions asked on the Free and the Business plan are not fully the same.
- The page types were sorted once, by one reader.
- Two citations lead to a client of Mierakigai. They are marked `A client of ours`, without the name and the address.

## Licence and citation
Creative Commons Attribution 4.0 International (CC BY 4.0).

Haryadi, L. S. (2026). *ChatGPT citations for Indonesian B2B buyer questions* (Version 1.0) [Data set]. Zenodo. https://doi.org/10.5281/zenodo.25664093

Article in Indonesian: https://luckyharyadi.com/id/insight/sumber-chatgpt/
