# Input Parameters

Every field a user can specify, its options, and how to pick a value when the user doesn't give one or says "I don't know, choose for me". All fields are optional unless marked **essential**. Users may answer in free text; map what they say onto these fields rather than making them fill a form. Multiple selections are allowed wherever more than one value makes sense (purposes, sources, platforms, audience groups, deliverables).

## Contents

1. Essential vs optional inputs
2. Guided Mode question order
3. Direct Mode parsing
4. Field catalogue (3.1 to 3.15)
5. Choosing defaults ("choose for me")
6. Conflict detection

---

## 1. Essential vs optional inputs

Only one input is truly essential: **the topic** (what the article is about). Everything else can be inferred or defaulted. A few inputs become essential in specific situations:

- **Follow-up or response article**: the previous or opposing article (text, file or URL), unless the user can summarize it. Without it, continuity can't be checked.
- **"Use my sources" / "based on this report"**: the materials themselves.
- **Strict length or format for a specific outlet**: the outlet's limits, if the user knows them.
- **Translation**: the target language(s).

## 2. Guided Mode question order

Ask in small rounds (two to four questions per round), each with a recommended default, and stop as soon as you have enough. Offer "choose for me" every time.

- **Round 1 (shape of the article):** topic in a sentence; purpose; who will read it; where it will be published.
- **Round 2 (voice and size):** language; approximate length; tone or style; position (supportive, opposing, neutral, balanced).
- **Round 3 (only if relevant):** research and source requirements, including the evidence strength each claim needs; delivery format (Word, PDF, plain text, Google Doc, ODF, HTML, WordPress); SEO; special inclusions (FAQ, case studies, statistics, quotes); previous articles or style samples; translation.

Skip any question the answer to which is already obvious from context. If the user says "just write it", stop asking, choose defaults, and show them in the brief summary.

## 3. Direct Mode parsing

Read the whole brief and map each statement to a field below. Then list (internally): fields set by the user, fields you will default, fields missing that matter, and conflicts. Ask only about missing items that would change the article substantially and conflicts you cannot reasonably resolve. Free-text "additional instructions" are binding requirements: track each one until delivery.

## 4. Field catalogue

### 3.1 Language and classification

- **Article language:** English, Arabic, Russian, Japanese, Hebrew, German, French, Spanish, Chinese, or any other language the user names. Not restricted to this list. Default: the language the user is writing in.
- **Article type:** Scientific, Technical, Political, Popular, Social, General, News, Other.
- **Subject area:** Science, Technology, Health, Medicine, Economics, Law, Government, Politics and Governance, Services, Support, Family, Relationships, Psychology and Mental Health, Sports, Language, Education, Society, International Affairs, Nature, Space, Philosophy, Science Fiction, Military, Security, Crisis, Breakthroughs, Dreams, Sexuality, Local Affairs, Culture, Other.

### 3.2 Purpose (one or more)

Publication; Marketing; Creating discussion and debate; Attracting a new audience; Introducing something new; Continuing a previous article; Responding to another article; Proving a claim; Refuting a claim; Building public trust; Covering a trend; Identifying a changing trend or direction; Answering a question; Other; Not sure.

### 3.3 Time context

- **Relates to:** Past, Present, Future, All time periods.
- **Follow-up article?** Yes, No, Maybe. For Yes or Maybe, request the previous article(s) and load `follow-up-and-continuity.md`.

### 3.4 Main content

- **Topic** (essential): free text.
- **Central keywords:** up to 10 words or phrases.
- **Additional instructions:** arguments, facts, ideas or messages that must appear. Binding.

### 3.5 Writing style

- **Style:** Scientific, Marketing-oriented, Friendly and conversational, Simple and accessible, General.
- **Tone:** Serious, Authoritative, Critical, Neutral, Optimistic, Inspirational, Provocative, Persuasive, Professional, Other.
- **Point of view:** First person, Second person, Third person, Objective.
- **Position:** Supportive, Opposing, Neutral, Balanced examination of positions.
- **Message intensity:** Gentle, Balanced, Direct, Strong and assertive.
- **Emotional level:** Rational, Emotional, Balanced combination.
- **Humor:** Yes, No, As appropriate.

### 3.6 Target audience

- **Gender:** Male, Female, All.
- **Groups:** Women, Men, Women and men, Families, Children, Teenagers, Children and teenagers, Everyone.
- **Age:** Children, 13–18, 18–25, 25–40, 40–60, 60+, All ages.
- **Knowledge:** With relevant knowledge, Without prior knowledge, Both.
- **Professional background:** General audience, Students, Professionals, Experts, Decision-makers.
- **Geography:** Local, Specific country, Regional, International.
- **Cultural background:** General, Specific (ask which), Other.

### 3.7 Length and structure

- **Pages:** 1–10.
- **Paragraphs per page:** 1–10.
- **Words per page:** up to 225, 250, 300, 350, 400, 450, or 500.
- **Line spacing:** Single, Double. Markdown has no line spacing; apply it when exporting to a document format, and note it in the delivery otherwise.
- **Lists, bullets, numbered sections:** Yes, No.
- **Structure:** Introduction-body-conclusion, Academic, Journalistic (inverted pyramid), Free, Custom (user describes it).
- **Include:** main title, subheadings, executive summary or abstract, conclusions, FAQ, practical examples, case studies and real-life stories (each Yes or No).

Target word count = pages × words per page. Treat it as a target within about ±10%, and report the actual count in the QA notes. If paragraphs per page are given, keep paragraphs roughly to words-per-page ÷ paragraphs-per-page.

### 3.8 Depth and complexity

- **Professional depth:** Basic, Intermediate, Advanced, Expert.
- **Language complexity:** Simple, Standard, Professional, Academic.
- **Level of detail:** Concise, Balanced, Detailed, Comprehensive.
- **Content approach:** Facts only, Facts and analysis, Opinions and interpretations, Combination.
- **Include:** advantages and disadvantages, opposing opinions, statistical data, expert quotes (each Yes or No). Expert quotes must be real, sourced quotations; never invent them.

### 3.9 Research and sources

- **Sources:** Academic research, Internet and online publications, User-provided files, Links to websites and articles, All available, Other.
- **Reliability:** Academic only, Official government and institutional, Reputable journalism, Any reliable source, Other.
- **Recency:** No restriction, Last 5 years, Last year, Last 6 months, Other.
- **Minimum sources:** 1–3, 4–7, 8–10, More than 10, Let Claude decide.
- **Required evidence strength per claim:** Not required; Any evidence; Only strong, reliable evidence; Choose for me. What each level means is defined in `research-and-fact-checking.md` (section 5).
- **Fact-checking:** Yes, No.
- **Highlight uncertainty and disagreements:** Yes, No.
- **Distinguish facts, estimates and opinions:** Yes, No.
- **Sources at the end:** Yes, No.
- **Citation style:** APA, MLA, Chicago, IEEE, Inline links, Simple bibliography, Let Claude decide.
- **Similar articles and reference materials:** website URLs, article URLs, files, papers, other. Analyze them and use them as the user instructs (as sources, as models of style or structure, or as material to respond to).

Details: `research-and-fact-checking.md`.

### 3.10 Marketing and SEO

- **SEO:** Enable, Disable, Let Claude decide.
- **Keywords:** User-provided, Claude-generated, Both.
- **SEO title and meta description:** Yes, No.
- **Optimize for Google Search:** Yes, No.
- **Internal and external links:** Yes, No.
- **Hashtags:** Yes, No.
- **Call to action:** Registration, Purchase, Sharing, Comments, Contact, None, Custom.

Details: `platforms-and-seo.md`.

### 3.11 Publication platform (one or more)

Websites, Forums and communities, Social media, News websites, Current affairs websites, Scientific publications, Newspapers, Magazines, Books, Academic journals, Bulletin boards, All platforms, Other. Adapt format, structure, tone and length to it (`platforms-and-seo.md`).

### 3.12 Previous content and author identity

- **Previous articles by the user:** Yes, No.
- **Keep a consistent writing style:** Yes, No.
- **Avoid repeating previous content:** Yes, No.
- **Connect to previous publications:** Yes, No.
- **Style references:** author names, publication names, article links, uploaded samples. Analyze characteristics; never copy protected text.

Details: `follow-up-and-continuity.md`.

### 3.13 Translation

- **Translate:** Yes, No, Maybe.
- If Yes: target language(s); one or several; literal or culturally adapted; preserve terminology and references; adapt examples and expressions to the target audience. The original always remains available.

Details: `multilingual-and-translation.md`.

### 3.14 Delivery format (one or more)

Word (.docx); PDF; Plain text (.txt); Google Doc; ODF text document (.odt); HTML; WordPress-ready. The article is always also given in Markdown in the chat. Every file carries an SEO title and a meta description written in the article's language (Arabic for an Arabic article). Details: `delivery-formats.md`.

### 3.15 Final quality assurance

Language editing; factual accuracy check; repetition and redundancy check; verify the article meets its objectives; quality report; overall quality score (each Yes or No). Default: always do the first four silently; produce the report and score only when asked or when the article is long or high-stakes.

Details: `editorial-style-and-qa.md`.

---

## 5. Choosing defaults ("choose for me")

Decide from the topic, purpose, audience and platform together, in that priority order. Explain a choice in one line only when it materially shapes the article. Useful patterns:

| Situation | Sensible defaults |
|---|---|
| Purpose "Publication", platform "Website", no audience | General adult audience, both knowledge levels; Simple and accessible or General style; Professional tone; third person; intro-body-conclusion with subheadings; ~800–1,200 words; SEO "let Claude decide" → on. |
| Scientific/academic type or journal platform | Academic structure, abstract, third person or objective, Professional or Academic complexity, Facts and analysis, academic and institutional sources, APA (or the field's norm), sources at end, fact-checking on. |
| News type or news site | Journalistic structure, neutral tone, objective POV, recent sources (last 6 months or newer), facts only or facts and analysis, inline attribution, no humor. |
| Marketing purpose | Marketing-oriented or conversational style, persuasive or optimistic tone, second person, clear call to action, SEO on, hashtags if social. |
| "Refuting a claim" or "Proving a claim" | Facts and analysis, direct intensity, rational emotional level, strong sourcing, opposing opinions included and addressed fairly. |
| "Creating discussion and debate" | Balanced or provocative tone, opposing opinions included, ends with open questions, comments call to action. |
| Children or teenagers | Simple language, short paragraphs, examples from their world, gentle intensity, no graphic detail; humor as appropriate. |
| Health, medicine, law, finance | Professional tone, cautious claims, official and academic sources, fact-checking on, distinguish information from advice. |
| Social media platform | Short (150–400 words or a thread), hook first line, conversational, hashtags, call to action. |
| Citation style unspecified | Inline links for web; APA for scientific and social science; Chicago for humanities and books; IEEE for engineering. |
| Evidence strength "choose for me" or unspecified | Health, medicine, law, finance, science, or a claim to prove or refute: only strong, reliable evidence. News and general explainers: any evidence (a named, reliable source for each factual claim). Opinion and marketing: any evidence for factual claims, with opinions labelled. Creative pieces and personal essays: not required. |
| Delivery format unspecified | The article in the chat. Add a file when the platform implies one: WordPress site → WordPress-ready; other website → HTML; publisher, print or editor → Word. |
| Minimum sources unspecified | Short opinion or popular piece: 3–5; standard explainer: 5–8; scientific or high-stakes: 8+. |

## 6. Conflict detection

Look for and resolve contradictions before writing. When the resolution is obvious, apply it and mention it; when it would change the article's nature, ask. Common conflicts:

- Length vs depth (1 page, "comprehensive", expert depth).
- Audience vs complexity (children, academic language).
- Position vs content approach ("strongly supportive" with "facts only, neutral tone").
- Recency vs topic (historical topic restricted to the last 6 months of sources).
- Platform vs structure (tweet thread with academic structure and abstract).
- Source reliability vs availability (academic sources only on a breaking-news topic).
- Evidence strength vs topic ("only strong evidence" on a new or under-studied topic where only small studies exist): say so, and offer to keep the weaker findings clearly labelled, or to drop them.
- Evidence strength "not required" on a health, legal or financial article: go ahead, but still never invent, and still tell readers the article is not professional advice.
- Gender or group targeting that conflicts with the stated purpose.
