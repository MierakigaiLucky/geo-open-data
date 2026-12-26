# Candi bentar gates and the identity of Bandung: social listening data

Study by Lucky Surya Haryadi (ORCID [0000-0001-9858-4929](https://orcid.org/0000-0001-9858-4929)), Mierakigai, Bandung.
Collected on 26 December 2026. Version 1.

**Questions:** why do people online push back against candi bentar style gates in Bandung, and why is former mayor Ridwan Kamil being mentioned again?

## Files
| File | Contents |
|---|---|
| `coded_comments.csv` | 4,463 items: 3,880 TikTok comments and 583 Threads posts and replies, one per row |
| `coder_check.csv` | 320 items coded a second time by another model that did not see the first codes |
| `codebook.md` | The coding instruction, unchanged |
| `ai_prompts.csv`, `ai_answers.csv` | 18 questions and the 54 answers of GPT, Claude and Gemini |
| `scripts/analyze.py` | Repeats the main tables from the two data files, no packages needed |
| `scripts/code_comments.py` | How the first coder was run |

## Columns of `coded_comments.csv`
| Column | Meaning |
|---|---|
| `item_id`, `post_id` | Numbers made for this data set. They do not lead back to the platform |
| `group` | `gates` (TikTok posts about the projects), `ridwan_kamil` or `threads` |
| `post_period`, `post_place`, `post_tone` | For the gates group: month the topic was in the news; project in `bandung`, `outside` Bandung or `general`; tone of the post: `friendly`, `news` or `critical` |
| `month`, `likes_band` | Month of the comment and a range of likes |
| `stance` | Toward the project: -1 rejects, 0 no position, 1 supports |
| `governor`, `ridwan_kamil` | View of the governor and of Ridwan Kamil: -1, 0, 1. Empty = not mentioned |
| `reasons` | Up to three codes from the codebook |
| `text`, `text_left_out` | The comment, or why it is left out |

## Privacy
User names, links and exact dates are removed. The text is given only for TikTok comments on the projects. It is left out for Threads (a sentence there can be searched back to its writer), for comments about a person's private life or that name private persons, and for insults. The codes of those rows are complete. Please do not try to identify anyone.

## Main numbers
- Share that rejects, of items with a position: TikTok on projects in Bandung 56% (1,832 items), TikTok on projects outside Bandung 49% (471), Threads 92% (193).
- By tone of the TikTok post: friendly 33%, news 59%, critical 68%. Location makes a difference under friendly posts only (10% outside, 42% in Bandung).
- Main reason: identity for the Gedung Sate gate (41%), money for projects outside Bandung (49%).
- Two coders agree on "rejects or not" for 93% of 320 items (kappa 0.84), on position for 84% (kappa 0.76). Place and tone of the 23 gate videos were read from the captions by two AI readers: 21 and 19 agree, and the pattern by tone is the same with both.

## Limits
- People who comment online are not a sample of residents. Home cities are unknown.
- The platforms choose which comments come first. There are 17 videos on projects in Bandung and only 4 on projects outside it, so the intervals are wide.
- Both coders are language models; a human coder is still missing.
- AI answers are data, not facts. Gemini answered without web search and is out of date. Claude answered six questions in one sitting.

## Licence and citation
Codes, codebook, scripts and documentation: Creative Commons Attribution 4.0 International (CC BY 4.0). The comments themselves belong to their writers and are included for research.

Haryadi, L. S. (2026). *Candi bentar gates and the identity of Bandung: social listening data* (Version 1) [Data set]. https://luckyharyadi.com/id/insight/candi-bentar-bandung/
