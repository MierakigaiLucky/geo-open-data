# Codebook v1 (frozen 2026-12-26) — Bandung "candi" design study
Coding instruction, exactly as given to both coders.

You code Indonesian / Sundanese / slang social media comments about Governor Dedi Mulyadi's (KDM, "bapak aing", "Dedi", "demul") candi-bentar style gates and fences in West Java: Gedung Sate gate (Nov 2025, Rp3.9 bn), Gedung Sate–Gasibu plaza closing part of Jl. Diponegoro (Apr–Oct 2026, Rp15.8 bn), provincial border gates (2026, about Rp3 bn each), the Gasibu fence that collapsed (early Dec 2026) and a gate at the Pasteur toll exit (Dec 2026). RK / Kang Emil = Ridwan Kamil, architect, former mayor of Bandung (2013–2018) and governor (2018–2023). Each item has the context of the post it was written on.
Code INTENDED meaning. Sarcasm: code the intent.
Fields:
- stance (toward the candi/plaza/gate PROJECT): -1 rejects or mocks it; 1 supports it or defends it against critics; 0 no position, unclear, off topic. Generic praise ("mantap","keren") on a post that shows the project = 1. Praise of KDM only as a person ("sehat selalu pak") = 0. Emoji-only = 0 unless plainly negative (🤮👎) or positive (👍❤️😍) on a project post.
- kdm (toward KDM as leader): -1, 0, 1.
- rk (toward Ridwan Kamil): 9 if RK is not mentioned; else -1, 0, 1. On a post about RK, a comment that clearly judges him counts as mentioned.
- reasons: 0 to 3 codes, only if the text states or clearly implies them:
  IDENTITY = does not fit Bandung / Sunda / Gedung Sate; looks like Bali, Java, Jogja, a kingdom, Purwakarta
  HERITAGE = damages or removes historic value
  PRIORITY = money or attention should go elsewhere (roads, floods, lighting, waste, jobs, poverty) or "not important"
  FUNCTION = traffic, closed road, lost public access, no use
  TASTE = ugly, tacky, poor build quality
  EGO = one man's taste, acting like a king, image building, no consultation
  RELIGION = idolatry, shaman, Hindu/temple objection
  SUNDA_PRIDE = proud of Sundanese / local culture, own culture over colonial
  BEAUTY = looks good, tidy, better than before
  COST_OK = cost is reasonable, or others spend more
  TRUST_KDM = trust in KDM or his results
  CRITIC_BIAS = critics are political, jealous, haters
  RK_TASTE = RK's design, city feel, parks, architect skill
  RK_SCANDAL = RK's private life, corruption, debt, wasted projects

## Known gaps for a next version
- "Generic praise on a project post = support" makes support look larger under posts by fans. Report it apart from support with a reason.
- Agreement on views of Ridwan Kamil is moderate (kappa 0.63). Split "his design" from "the person" into two fields.
- No human coder yet. A thesis should add at least two, on 300 items or more.
