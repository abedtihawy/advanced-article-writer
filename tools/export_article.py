#!/usr/bin/env python3
# Optional helper, not part of the plugin. Usage is in the docstring below.
"""Export a finished Markdown article to delivery formats, with SEO title and
meta description in the article's language and right-to-left support.

Usage:
  python export_article.py article.md --lang ar \
      --seo-title "..." --meta-description "..." \
      --formats docx,pdf,txt,odt,html,wordpress,gdoc \
      [--slug my-article] [--keywords "k1, k2"] [--out-dir DIR] [--basename NAME]

The input file should hold the article itself (title as the first "# " heading,
body, and references if wanted), not editorial notes or QA reports.

Needs pandoc. PDF also needs LibreOffice (soffice). Exits non-zero, with a
plain message, if a needed tool is missing.
"""
import argparse
import os
import re
import shutil
import subprocess
import sys
import tempfile

RTL_LANGS = {"ar", "he", "fa", "ur", "yi", "ps", "ckb", "dv", "sd", "ug"}
LABELS = {
    "ar": ("بيانات تحسين محركات البحث (SEO)", "عنوان SEO", "وصف الميتا", "الرابط المختصر", "الكلمات المفتاحية"),
    "he": ("נתוני SEO", "כותרת SEO", "תיאור מטא", "כתובת מקוצרת", "מילות מפתח"),
    "fr": ("Données SEO", "Titre SEO", "Méta-description", "Slug", "Mots-clés"),
    "es": ("Datos SEO", "Título SEO", "Meta descripción", "Slug", "Palabras clave"),
    "de": ("SEO-Angaben", "SEO-Titel", "Meta-Beschreibung", "Slug", "Schlüsselwörter"),
    "en": ("SEO", "SEO title", "Meta description", "Slug", "Keywords"),
}
ALL = ["docx", "pdf", "txt", "odt", "html", "wordpress", "gdoc"]


def need(tool):
    if not shutil.which(tool):
        sys.exit(f"Missing tool: {tool}. Install it, or deliver another format.")


def pandoc(args, text=None):
    need("pandoc")
    r = subprocess.run(["pandoc", *args], input=text, capture_output=True, text=True)
    if r.returncode:
        sys.exit(f"pandoc failed: {r.stderr.strip()}")
    return r.stdout


def split_title(md):
    m = re.search(r"^# (.+)$", md, re.M)
    if not m:
        return None, md
    return m.group(1).strip(), (md[: m.start()] + md[m.end():]).lstrip("\n")


def seo_block_md(a, lab):
    lines = [f"## {lab[0]}", "", f"- **{lab[1]}:** {a.seo_title}", f"- **{lab[2]}:** {a.meta_description}"]
    if a.slug:
        lines.append(f"- **{lab[3]}:** {a.slug}")
    if a.keywords:
        lines.append(f"- **{lab[4]}:** {a.keywords}")
    return "\n".join(lines) + "\n"


def meta_args(a, title, rtl):
    m = ["-M", f"title={title or a.seo_title}", "-M", f"lang={a.lang}",
         "-M", f"subject={a.seo_title}", "-M", f"description={a.meta_description}"]
    if a.keywords:
        m += ["-M", f"keywords={a.keywords}"]
    if rtl:
        m += ["-M", "dir=rtl"]
    return m


def main():
    p = argparse.ArgumentParser()
    p.add_argument("input")
    p.add_argument("--lang", required=True, help="BCP-47 code, e.g. ar, en, fr")
    p.add_argument("--seo-title", required=True)
    p.add_argument("--meta-description", required=True)
    p.add_argument("--formats", default="docx,html")
    p.add_argument("--slug", default="")
    p.add_argument("--keywords", default="")
    p.add_argument("--out-dir", default=".")
    p.add_argument("--basename", default="")
    a = p.parse_args()

    fmts = [f.strip().lower() for f in a.formats.split(",") if f.strip()]
    bad = [f for f in fmts if f not in ALL]
    if bad:
        sys.exit(f"Unknown format(s): {bad}. Choose from {ALL}.")
    md = open(a.input, encoding="utf-8").read()
    title, body = split_title(md)
    base = a.basename or os.path.splitext(os.path.basename(a.input))[0]
    os.makedirs(a.out_dir, exist_ok=True)
    lang = a.lang.split("-")[0].lower()
    rtl = lang in RTL_LANGS
    lab = LABELS.get(lang, LABELS["en"])
    out = lambda ext: os.path.join(a.out_dir, f"{base}.{ext}")
    written = []

    # Word, ODF, Google Doc, PDF: title from metadata, SEO block visible at the end,
    # SEO title and description also stored in the document properties.
    doc_md = body.rstrip() + "\n\n" + seo_block_md(a, lab)
    docx_path = None
    if any(f in fmts for f in ("docx", "gdoc", "pdf")):
        docx_path = out("docx") if "docx" in fmts else os.path.join(tempfile.mkdtemp(), f"{base}.docx")
        pandoc(["-f", "markdown", "-t", "docx", "-o", docx_path, *meta_args(a, title, rtl)], doc_md)
        if "docx" in fmts:
            written.append(docx_path)
    if "gdoc" in fmts:
        g = os.path.join(a.out_dir, f"{base}-for-google-docs.docx")
        shutil.copy(docx_path, g)
        written.append(g)
    if "odt" in fmts:
        pandoc(["-f", "markdown", "-t", "odt", "-o", out("odt"), *meta_args(a, title, rtl)], doc_md)
        written.append(out("odt"))
    if "pdf" in fmts:
        need("soffice")
        tmp = tempfile.mkdtemp()
        r = subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", tmp, docx_path],
                           capture_output=True, text=True)
        produced = os.path.join(tmp, os.path.splitext(os.path.basename(docx_path))[0] + ".pdf")
        if r.returncode or not os.path.exists(produced):
            sys.exit(f"PDF conversion failed: {r.stderr.strip()}")
        shutil.move(produced, out("pdf"))
        written.append(out("pdf"))

    # HTML: full page; SEO title in <title>, meta description in <meta>.
    if "html" in fmts:
        args = ["-f", "markdown", "-t", "html5", "--standalone", "--wrap=none", "-o", out("html"),
                "-M", f"pagetitle={a.seo_title}", "-M", f"description-meta={a.meta_description}",
                "-M", f"lang={a.lang}"]
        if a.keywords:
            args += ["-M", f"keywords={a.keywords}"]
        if rtl:
            args += ["-M", "dir=rtl"]
        pandoc(args, md)
        written.append(out("html"))

    # WordPress: body HTML without the H1 (WordPress takes the title separately),
    # plus a sidecar with the fields to paste into the post and the SEO plugin.
    if "wordpress" in fmts:
        frag = pandoc(["-f", "markdown", "-t", "html5", "--wrap=none"], body)
        wp = os.path.join(a.out_dir, f"{base}-wordpress.html")
        open(wp, "w", encoding="utf-8").write(frag)
        side = os.path.join(a.out_dir, f"{base}-wordpress-seo.txt")
        open(side, "w", encoding="utf-8").write(
            f"Post title: {title or a.seo_title}\n"
            f"SEO title (Yoast / Rank Math): {a.seo_title}\n"
            f"Meta description: {a.meta_description}\n"
            + (f"Slug: {a.slug}\n" if a.slug else "")
            + (f"Focus keyphrase: {a.keywords.split(',')[0].strip()}\n" if a.keywords else "")
            + "\nPaste the .html file into the block editor's Code editor (or a Classic block, Text tab).\n")
        written += [wp, side]

    # Plain text: SEO block first, then the article.
    if "txt" in fmts:
        plain = pandoc(["-f", "markdown", "-t", "plain", "--wrap=none"], md)
        head = f"{lab[1]}: {a.seo_title}\n{lab[2]}: {a.meta_description}\n"
        if a.slug:
            head += f"{lab[3]}: {a.slug}\n"
        open(out("txt"), "w", encoding="utf-8").write(head + "\n" + "=" * 40 + "\n\n" + plain)
        written.append(out("txt"))

    for w in written:
        print(w)


if __name__ == "__main__":
    main()
