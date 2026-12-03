"""Render a lab's instructions (Markdown) to a branded A4 PDF with headless Chromium (Playwright).

render_many([(markdown_text, out_pdf), ...], footer) — one browser for all labs. Images are referenced by
absolute path in the Markdown (![alt](/abs/path.png)) and embedded as data URIs, so the PDF is self-contained.
House look: Cambria headings, Calibri body, terracotta accent (C434/C978 theme)."""
import base64, mimetypes, os, re
import markdown

CSS = """
@page { size: A4; margin: 16mm 15mm 18mm 15mm; }
body { font-family: Calibri, 'Segoe UI', Arial, sans-serif; font-size: 10.5pt; color: #2B2A27; line-height: 1.42; }
h1 { font-family: Cambria, Georgia, serif; font-size: 19pt; color: #2B2A27; margin: 0 0 4pt; border-bottom: 3px solid #C8643B; padding-bottom: 6pt; }
h2 { font-family: Cambria, Georgia, serif; font-size: 13.5pt; color: #A8402F; margin: 14pt 0 4pt; page-break-after: avoid; }
h3 { font-family: Cambria, Georgia, serif; font-size: 11.5pt; color: #2B2A27; margin: 10pt 0 2pt; page-break-after: avoid; }
p { margin: 3pt 0 5pt; }
code { font-family: Consolas, Menlo, monospace; font-size: 9.2pt; background: #F3EEE6; padding: 0 2pt; border-radius: 2pt; }
pre { background: #2B2A27; color: #F1EDE4; padding: 7pt 9pt; border-radius: 4pt; white-space: pre-wrap; word-break: break-word; page-break-inside: avoid; }
pre code { background: none; color: inherit; padding: 0; font-size: 9.2pt; }
table { border-collapse: collapse; width: 100%; margin: 5pt 0 8pt; font-size: 9.4pt; page-break-inside: avoid; }
th { background: #2B2A27; color: #fff; text-align: left; padding: 4pt 5pt; }
td { border-bottom: 1px solid #E2DDD3; padding: 4pt 5pt; vertical-align: top; }
tr:nth-child(even) td { background: #FAF7F2; }
img { max-width: 100%; border: 1px solid #D9D3C7; border-radius: 4pt; margin: 4pt 0; }
.meta { color: #6B675F; font-size: 9.5pt; }
ul { margin: 2pt 0 6pt 14pt; padding: 0; } li { margin: 1.5pt 0; }
a { color: #1F6F6B; text-decoration: none; }
hr { border: 0; border-top: 1px solid #E2DDD3; margin: 10pt 0; }
"""


def _embed_images(html):
    def sub(m):
        path = m.group(1)
        if path.startswith(("http:", "https:", "data:")) or not os.path.exists(path):
            return m.group(0)
        mime = mimetypes.guess_type(path)[0] or "image/png"
        data = base64.b64encode(open(path, "rb").read()).decode()
        return f'src="data:{mime};base64,{data}"'
    return re.sub(r'src="([^"]+)"', sub, html)


_CODE = re.compile(r"(```.*?```|`[^`\n]*`)", re.S)
_HTML = "p|b|i|em|strong|br|hr|span|div|a|img|small|sup|sub|u|code|pre|ul|ol|li|table|thead|tbody|tr|td|th|h[1-6]"
_PLACEHOLDER = re.compile(rf"<(?!/?(?:{_HTML})(?:\s+[\w-]+\s*=[^<>]*|\s*/?)>|https?://)")   # a tag is <b>, <hr/> or <p class=...>; "<a random ID>" stays text


def escape_placeholders(md_text):
    """Escape every '<' outside code that does not open a known HTML tag or an <https://…> autolink, so a placeholder
    such as <YOUR EMAIL> or $json.output.<field> prints instead of being swallowed as an unknown tag (C978 v3.0 QA,
    Labs 1 and 9). The builders' own markup (<p class='meta'>, <b>, <hr/>, <br>) is left as HTML (QA re-check)."""
    parts = _CODE.split(md_text)
    return "".join(p if i % 2 else _PLACEHOLDER.sub("&lt;", p) for i, p in enumerate(parts))


def to_html(md_text):
    body = markdown.markdown(escape_placeholders(md_text), extensions=["tables", "fenced_code", "sane_lists"])
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>{_embed_images(body)}</body></html>"


def render_many(jobs, footer):
    from playwright.sync_api import sync_playwright
    foot = (f"<div style='font-family:Calibri,Arial;font-size:7.5pt;color:#8A867D;width:100%;padding:0 15mm;"
            f"display:flex;justify-content:space-between'><span>{footer}</span>"
            "<span>Page <span class='pageNumber'></span> of <span class='totalPages'></span></span></div>")
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for md_text, out in jobs:
            pg.set_content(to_html(md_text), wait_until="load")
            pdf = pg.pdf(format="A4", print_background=True, display_header_footer=True,
                   header_template="<div></div>", footer_template=foot,
                   margin=dict(top="16mm", bottom="18mm", left="15mm", right="15mm"))
            from syncfs import write_if_changed      # unchanged PDFs are not rewritten (iCloud conflict copies)
            print("Saved" if write_if_changed(out, pdf) else "Unchanged", out)
        b.close()
