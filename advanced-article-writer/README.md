# Advanced Article Writer (Claude skill)

Takes a user from an article idea or a detailed brief to a researched, edited, publication-ready article, in any language, for any audience and platform. Supports Guided Mode (conversational intake), Direct Mode (full brief in one message), "choose for me" defaults, research with citation integrity, follow-ups and responses, translation, SEO and platform adaptation, QA reports, and revisions.

## Install

- Claude Code: copy this folder to `~/.claude/skills/advanced-article-writer/` (personal) or `<project>/.claude/skills/advanced-article-writer/` (project).
- Claude.ai / Claude app: upload a zip of this folder under Customize > Skills > + > Create skill > Upload a skill (code execution must be on).

It activates automatically when you ask for an article, blog post, op-ed, news piece, follow-up, response, rewrite, SEO version or translation. You can also call it by name: "use the advanced-article-writer skill".

## Structure

```
SKILL.md                                   core principles, modes, workflow summary, loading table
references/input-parameters.md             every input field, defaults, conflict detection
references/workflow.md                     10 stages, outline, writing standards, deliverables, revisions
references/research-and-fact-checking.md   research, verification, integrity, citations
references/editorial-style-and-qa.md       style by type, phrases to avoid, QA checklist, report, score
references/multilingual-and-translation.md any language, RTL, translation
references/follow-up-and-continuity.md     follow-ups, responses, voice matching
references/platforms-and-seo.md            platform table, SEO, hashtags, CTA
references/delivery-formats.md             Word, PDF, text, Google Doc, ODF, HTML, WordPress files
scripts/export_article.py                  exports an article to those formats (needs pandoc; PDF needs LibreOffice)
evals/                                     test scenarios: a prompt and graders for each
```

## Extending

- New input field or option: add it to `references/input-parameters.md` (catalogue + a default rule if useful).
- New platform: add a row to the table in `references/platforms-and-seo.md`.
- New article type: add a row to the style table in `references/editorial-style-and-qa.md`.
- New specialised area (e.g. press releases, grant writing): add a new file under `references/` and one row to the loading table in `SKILL.md`.
- Keep each rule in one file only; SKILL.md points to details rather than repeating them.
