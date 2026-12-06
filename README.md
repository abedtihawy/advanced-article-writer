# Advanced Article Writer · a Claude skill

**[العربية](README.ar.md)** · English

A free, open-source [Claude skill](https://support.claude.com/en/articles/12512180-use-skills-in-claude) that turns Claude into a small editorial team: editor, researcher, writer, fact-checker and copy editor. It takes you from a one-line idea or a full brief to a researched, checked, publication-ready article, in any language.

## What it does

- **Two ways to start.** Guided mode asks 2 to 4 short questions, each with a suggested default. Direct mode takes a full brief and writes without extra questions. Say "choose for me" and it picks sensible defaults and tells you what it chose.
- **Research you can check.** Figures and studies are linked to real sources it consulted. No invented statistics. You can set the evidence bar per claim (any, or strong evidence only).
- **Any language, right-to-left included.** Writes natively (not translated from English), with correct punctuation for Arabic, Hebrew, Persian, Urdu and others. Translations keep the original and adapt culturally.
- **Follow-ups and responses** that pick up an earlier article without repeating it, and can match your previous writing voice.
- **SEO and platforms.** SEO title and meta description in the article's language, hashtags, calls to action, and per-platform adaptation (website, LinkedIn, Medium, newsletter and more).
- **Ready-to-publish files.** Word, PDF, plain text, Google Docs, ODF, HTML and WordPress-ready HTML, with RTL set correctly (uses pandoc; an optional one-step script is in [`tools/`](tools/)).
- **Quality report** after each article, and revisions that change only what you asked for.

## Install

**Claude app / claude.ai**
1. Download `advanced-article-writer.zip` from the [latest release](https://github.com/abedtihawy/advanced-article-writer/releases/latest). Don't unzip it. (Or zip the folder `plugins/advanced-article-writer/skills/advanced-article-writer` yourself.)
2. Make sure **Settings → Capabilities → Code execution and file creation** is on.
3. Go to **Customize → Skills**, click **+**, then **Create skill → Upload a skill**, and choose the zip.

Skills work on all Claude plans, including Free. On Team and Enterprise an owner may need to allow them first. See [Anthropic's guide](https://support.claude.com/en/articles/12512180-use-skills-in-claude).

**Claude Code (as a plugin, recommended)**
```
/plugin install advanced-article-writer --marketplace abedtihawy/advanced-article-writer
```

**Claude Code (as a plain skill)**
```bash
git clone https://github.com/abedtihawy/advanced-article-writer.git
# personal (all projects)
cp -r advanced-article-writer/plugins/advanced-article-writer/skills/advanced-article-writer ~/.claude/skills/
# or for one project only
cp -r advanced-article-writer/plugins/advanced-article-writer/skills/advanced-article-writer <your-project>/.claude/skills/
```

**Optional, for file export:** install [pandoc](https://pandoc.org/installing.html). PDF export also needs [LibreOffice](https://www.libreoffice.org/).

## Use it

Just ask for an article. The skill activates on its own for articles, blog posts, op-eds, news pieces, follow-ups, rewrites, SEO versions and translations. Some prompts to try:

- `Write an article about remote work.` (Guided mode: it asks a few questions first.)
- `Write a 1,200-word blog post for small-business owners on email marketing, conversational, 3 examples, a 4-question FAQ, and a contact CTA. Add SEO title and meta.` (Direct mode.)
- `اكتب مقالًا عن فوائد القراءة للأطفال، واختر أنت الباقي.` ("Choose for me", in Arabic.)
- `Translate this article into German and Spanish and keep the English original.`

## Example output

[`examples/selenium-fertility-ar/`](examples/selenium-fertility-ar/) is an Arabic health article (~950 words) written with the skill: six peer-reviewed or official sources from the last six years, a medical disclaimer, and the same article exported to Word, PDF, HTML and WordPress-ready HTML with its SEO fields.

## Does it help? Test results

Nine test scenarios, each run with and without the skill (one run each):

| | With skill | Without skill |
|---|---|---|
| Checks passed | **32 / 32 (100%)** | 26 / 32 (82% average) |

The biggest gains were asking questions before writing on a thin request, linking every figure to a source, and keeping to a length limit. In 6 of 9 scenarios Claude without the skill also passed. Full details and caveats: [docs/eval-results.md](docs/eval-results.md).

## Repository layout

```
.claude-plugin/marketplace.json           lets Claude Code install the plugin from this repo
plugins/advanced-article-writer/          the plugin (what the Claude directory lists)
  .claude-plugin/plugin.json              plugin manifest and icon
  skills/advanced-article-writer/         the skill (copy this folder to install it on its own)
    SKILL.md                              core principles, modes, workflow
    references/                           detailed rules, loaded only when needed
  evals/                                  10 test scenarios with graders
tools/export_article.py                   optional one-step export to Word, PDF, HTML, WordPress and more
examples/                                 sample articles made with the skill
docs/eval-results.md                      test results
```

## Contributing

Issues and pull requests are welcome: new platforms, article types, languages, or test scenarios. See `plugins/advanced-article-writer/skills/advanced-article-writer/README.md` for where each kind of rule lives. Please keep each rule in one file.

## Need more?

Custom versions of this skill for your brand or newsroom, content writing, and team training are available. Open an issue or contact: [LinkedIn](https://www.linkedin.com/in/abed-tihawy-8280a2a/).

## License

[MIT](LICENSE). Free for personal and commercial use.

> Articles produced with this skill are drafts to review. Check facts, especially for health, legal and financial topics, before you publish.
