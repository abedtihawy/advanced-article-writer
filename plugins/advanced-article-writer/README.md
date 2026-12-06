# Advanced Article Writer

Advanced Article Writer turns Claude into a small editorial team: editor, researcher, writer, fact-checker and copy editor. It takes you from a one-line idea or a detailed brief to a researched, checked, publication-ready article, in any language, for any audience and platform.

## What it does

- **Guided or direct.** On a thin request it asks 2 to 4 short questions, each with a suggested default. With a full brief it writes straight away. Say "choose for me" and it picks sensible defaults and tells you what it chose.
- **Sources you can check.** Figures and studies are linked to the sources it actually consulted. It does not invent statistics, and you can require strong evidence only.
- **Any language.** Writes natively in the target language, including Arabic, Hebrew, Persian and Urdu with right-to-left layout and correct punctuation. Translations keep the original and adapt culturally.
- **Follow-ups and responses** that continue an earlier article without repeating it, and can match your writing voice.
- **SEO and platforms.** SEO title and meta description in the article's language, hashtags, calls to action, and adaptation for websites, LinkedIn, Medium, newsletters and more.
- **Files.** Word, PDF, plain text, Google Docs, ODF, HTML and WordPress-ready HTML.
- **Quality report** after each article, and revisions that change only what you asked for.

## Install

In Claude Code:

```
/plugin install advanced-article-writer --marketplace abedtihawy/advanced-article-writer
```

On claude.ai and the Claude app, add it from the directory, or upload the skill zip from the repository's `dist/` folder under Customize → Skills.

## How to use it

Ask for an article, blog post, op-ed, news piece, follow-up, rewrite, SEO version or translation, and the skill starts on its own. For example: "Write an article about remote work" or "اكتب مقالًا عن فوائد القراءة للأطفال، واختر أنت الباقي".

## What it runs and connects to

- The skill is instructions for Claude. It has no hooks, MCP servers or background processes, and it sends no data anywhere by itself.
- When an article needs research, Claude uses its own web search and fetch tools, as in any conversation.
- File export uses the bundled script `skills/advanced-article-writer/scripts/export_article.py`, which runs only when you ask for a file. It calls `pandoc` (and LibreOffice for PDF) on your machine, reads the article you give it, and writes files to a local folder. It makes no network requests.

## License

MIT. Source, examples and test results: https://github.com/abedtihawy/advanced-article-writer
