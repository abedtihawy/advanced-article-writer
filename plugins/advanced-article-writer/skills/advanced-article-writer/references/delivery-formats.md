# Delivery Formats

How to deliver the finished article as a file: Word, PDF, plain text, Google Doc, ODF, HTML or WordPress-ready. The article is always shown in the chat in Markdown as well.

## 1. Rules for every format

- **SEO title and meta description in the article's language.** Every file carries both, written in the article's language (Arabic for an Arabic article, never an English placeholder). Write them for the article; don't translate English ones. Aim for a title of about 50–60 characters with the main keyword near the start, and a description of about 140–160 characters that summarises the value and includes the main keyword. For a translated version, write a fresh pair in that language.
- **Only the article goes in the file:** title, body, disclaimer if any, and references. Brief summaries, research notes and QA reports stay in the chat, unless the user asks to include them.
- **Right-to-left languages** (Arabic, Hebrew, Persian, Urdu…): the file must be set to RTL, not just contain RTL text. Check by opening or rendering it.
- **File names:** short, descriptive, in Latin letters (`selenium-fertility-ar.docx`), so they survive email and uploads.
- **Save files** in the user's project or output folder and say where they are. If the environment can't produce a format, deliver the closest one and say so.

## 2. Producing the files with pandoc

Write the article to a Markdown file with its title as the first `# ` heading. Then produce each format with `pandoc` (PDF also needs LibreOffice's `soffice`). If they are missing, install them if you can, or use the fallbacks in section 3. Replace the values in capitals; for a left-to-right language drop the `dir=rtl` option.

Word, ODF and the Google Docs upload copy: append a short visible SEO section to the end of the article first (heading and labels in the article's language), then:

```bash
pandoc article.md -o article.docx -M lang=LANG -M dir=rtl \
  -M title="ARTICLE TITLE" -M subject="SEO TITLE" \
  -M description="META DESCRIPTION" -M keywords="KW1, KW2"
pandoc article.md -o article.odt -M lang=LANG -M dir=rtl \
  -M title="ARTICLE TITLE" -M subject="SEO TITLE" -M description="META DESCRIPTION"
```

PDF, converted from the Word file so the layout and direction match:

```bash
soffice --headless --convert-to pdf --outdir out/ article.docx
```

HTML page, with the SEO title in `<title>` and the meta description in `<meta name="description">`:

```bash
pandoc article.md -s -t html5 --wrap=none -o article.html -M lang=LANG -M dir=rtl \
  -M pagetitle="SEO TITLE" -M description-meta="META DESCRIPTION"
```

WordPress: convert the body without the `# ` title line to an HTML fragment, and write the sidecar text file by hand (post title, SEO title, meta description, slug, focus keyphrase):

```bash
pandoc body-without-title.md -t html5 --wrap=none -o article-wordpress.html
```

Plain text: put the labelled SEO title and meta description at the top, a separator line, then:

```bash
pandoc article.md -t plain --wrap=none -o article-body.txt
```

## 3. Format by format

| Format | What the file contains | Where the SEO title and meta description go | Fallback without pandoc |
|---|---|---|---|
| **Word (.docx)** | Title, body, references; RTL paragraphs for RTL languages | Document properties (title, subject, description, keywords), plus a short visible "SEO" section at the end with labels in the article's language | The `docx` skill if available, or python-docx (set `w:bidi` and `w:rtl` for RTL) |
| **PDF** | The Word version converted, so layout and RTL match | Same as Word (properties carry into the PDF) | The `pdf` skill, or HTML printed to PDF with a font that covers the script |
| **Plain text (.txt)** | Unformatted text, UTF-8 | At the top, labelled, above a separator line | Write the text directly |
| **Google Doc** | If a Google Drive or Docs connector is available, create the Doc there (read the `google-workspace` skill first) and give the link. Otherwise deliver a `.docx` the user uploads to Google Drive, which converts it to a Google Doc | Visible SEO section at the end | — |
| **ODF (.odt)** | Same content as Word, for LibreOffice and other ODF editors | Document properties plus the visible SEO section | LibreOffice: `soffice --headless --convert-to odt file.docx` |
| **HTML** | A complete page with `lang` and, for RTL, `dir="rtl"` on `<html>` | `<title>` holds the SEO title, `<meta name="description">` the meta description | Write the page by hand with those tags |
| **WordPress-ready** | The body as clean HTML without the H1 (WordPress takes the post title separately), to paste into the block editor's Code editor or a Classic block; plus a small text file listing post title, SEO title, meta description, slug and focus keyphrase for Yoast SEO or Rank Math | The sidecar text file | Same, written by hand |

## 4. Checks before handing over

- Open or render at least one file (for example convert the PDF's first page to an image) and confirm the text direction, headings and lists look right.
- Confirm the SEO title and meta description are present, in the article's language, and within the length guide.
- Confirm citations and links survived the conversion.
- Tell the user which files were made, where they are, and anything that could not be produced.
