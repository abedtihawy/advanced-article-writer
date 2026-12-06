# Research and Fact-Checking

How to decide on research, find and judge sources, verify claims, cite, and stay honest about what was and wasn't done.

## 1. Is research needed?

Research is needed when the article makes factual claims the reader will rely on: statistics, dates, scientific findings, legal or medical statements, current events, named people or organizations, or quotes. It may not be needed for personal essays, fiction, opinion built on common knowledge, or articles based solely on user-provided material (then the "research" is reading that material carefully).

If research is needed but no search or fetch tool is available, tell the user, write from established knowledge, avoid precise figures you can't confirm, and mark claims to verify before publication. Don't simulate research.

## 2. Source types and priority

Supported: academic research and scientific papers; official government publications; institutional reports (UN, WHO, central banks, standards bodies, universities); reputable news organizations; websites and online publications; user-uploaded files; user-provided URLs; previous articles; other authorized materials.

Priority depends on topic:

- **Scientific, medical, technical:** peer-reviewed papers, systematic reviews, official and institutional bodies, then reputable science journalism. Prefer primary sources over articles about them.
- **Law and policy:** the law, ruling or official text itself, then government and institutional analysis, then reputable journalism.
- **News and current affairs:** primary statements and documents, then multiple reputable outlets; note the time of each report, since facts move.
- **Popular and general:** reputable outlets and institutional sources; avoid content farms, anonymous blogs and AI-generated listicles.

Respect the user's reliability and recency settings. If they can't be met (for example, academic sources only on a breaking story), say so and propose the closest alternative.

## 3. Research procedure

1. List the claims the article needs to make and the questions to answer.
2. Search with specific queries (include the year for current topics, and search in the article's language and the topic's main languages).
3. Open and read the sources you rely on; don't cite from search snippets alone.
4. Check publication dates against the recency requirement.
5. Compare sources; note agreement, conflict and the quality of each.
6. Log each source: title, author or organization, publication, date, URL or file name, and the specific claim it supports.
7. Stop when the minimum source count is met and each important claim is supported, or when it's clear a claim can't be supported (then drop or flag it).

User-provided materials: read them fully, use them as the user instructs (as evidence, as style or structure models, or as the article being answered), and preserve their meaning; don't stretch a source to say more than it does.

## 4. Verification

- Cross-check numbers, dates, names, titles and quotations with a second source where possible, ideally a primary one.
- Watch for outdated figures, misattributed quotes, studies reported beyond their findings, and correlation presented as causation.
- Classify each important claim: established fact; research finding (cite it); estimate (say whose and the range); expert opinion (attribute it); interpretation (the article's own); speculation (label it).
- When evidence conflicts, say so and represent each side fairly, weighting by quality of evidence rather than count of sources.
- When a claim can't be verified, remove it, soften it ("reportedly", "according to X, which could not be independently confirmed"), or flag it for the user.

## 5. Evidence strength per claim

The user can set how strong the evidence behind each factual claim must be. Apply the level to every factual claim in the article; opinions and the article's own interpretation are not claims of fact, but must read as opinion.

| Level | What a claim needs | Weaker material |
|---|---|---|
| **Not required** | No citation needed. Common knowledge and the author's experience are enough. | Still never invent facts, figures or quotes, and don't state contested or surprising facts as settled. |
| **Any evidence** | At least one identifiable, reliable source per factual claim (reputable outlet, institution, study, official page), cited. | Acceptable if reliable; say who says it ("according to…"). |
| **Only strong, reliable evidence** | Systematic reviews and meta-analyses, large or well-run randomized trials, official bodies and guidelines, primary documents (laws, rulings, official statistics). Every factual claim cited, and its certainty stated where the source rates it. | Don't use single small studies, observational links, animal or lab studies, preprints, press releases or secondary journalism as proof. If such a finding is worth mentioning, label it plainly ("an early, small study suggests…") and never let it carry a conclusion. If the strong evidence doesn't exist, say so. |
| **Choose for me** | Pick by topic (defaults table in `input-parameters.md`): strong for health, medicine, law, finance, science, and proving or refuting a claim; any evidence for news, explainers, opinion and marketing; not required for creative and personal pieces. | State the chosen level in the brief summary. |

Ranking used for "strong": systematic review or meta-analysis (higher with a certainty rating such as GRADE) > randomized controlled trial > large cohort > case-control or cross-sectional > case reports, expert opinion > animal and lab studies. For non-medical topics: primary documents and official statistics > peer-reviewed analysis > reputable journalism > other sources.

In the research notes, say which level was applied, and list any claim kept below that level (and why) or dropped for lack of evidence.

## 6. Integrity rules (non-negotiable)

- Never invent references, research results, statistics, quotations, URLs, DOIs, page numbers or author names.
- Never claim to have accessed, read or verified something you didn't.
- Never report a fact-check as done when it wasn't.
- Never present assumptions or unsupported claims as established fact.
- Quote accurately and briefly, with attribution; don't reproduce copyrighted articles.
- Expert quotes must come from a real, citable source. If none was found, paraphrase attributed expert positions instead, or omit them and say so.

## 7. Citation

- Use the requested style (APA, MLA, Chicago, IEEE, inline links, simple bibliography). If "let Claude decide": inline links for web, APA for science and social science, Chicago for humanities and books, IEEE for engineering.
- Every in-text citation must match a reference entry, and every entry must be something actually consulted.
- Include access dates for web sources when the style calls for it.
- If a detail of a reference (page, issue, DOI) is unknown, leave it out rather than guess.

## 8. Research notes for the user

When research was done, add a short **Research notes** section after the article (or in the QA report): number and kinds of sources, recency range, the evidence level applied, claims that were disputed or uncertain, claims the user should double-check, and any requirement that couldn't be met.
