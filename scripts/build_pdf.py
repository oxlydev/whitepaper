"""
Build the paged PDF of the whitepaper from the GitBook markdown in this repo.

    python3.9 scripts/build_pdf.py id      # → build/oxly-whitepaper-id.html
    python3.9 scripts/build_pdf.py en
    node scripts/render_pdf.mjs build/oxly-whitepaper-id.html pdf/oxly-whitepaper-id.pdf

Chapters follow <lang>/SUMMARY.md. The look (cover, contents with page numbers, running header, A4 pages via
Paged.js) comes from scripts/paged.css. Figures are the SVGs in <lang>/.gitbook/assets. Needs: python-markdown.
"""
import base64, html, os, re, sys
import markdown

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LANG = (sys.argv[1] if len(sys.argv) > 1 else "id").lower()
EN = LANG == "en"
SRC = os.path.join(ROOT, LANG)
OUT = os.path.join(ROOT, "build", f"oxly-whitepaper-{LANG}.html")
CSS = open(os.path.join(ROOT, "scripts", "paged.css"), encoding="utf-8").read()
LOGO = os.path.join(ROOT, "scripts", "logo.png")

def chapters():
    for line in open(os.path.join(SRC, "SUMMARY.md"), encoding="utf-8"):
        m = re.match(r"\* \[(.+?)\]\((.+?\.md)\)", line.strip())
        if m and m.group(2) != "README.md":
            yield m.group(2)

def gitbook_to_md(md: str) -> str:
    md = re.sub(r"\*{4}([^*]+?)\*\*\.\*\*", r"**\1.**", md)          # "****Title**.**" → "**Title.**"
    md = md.replace("****", "**")
    def hint(m):
        cls = "callout gold" if m.group(1) in ("warning", "danger") else "callout"
        inner = markdown.markdown(m.group(2).strip(), extensions=["tables"])
        return f'<div class="{cls}">{inner}</div>'
    md = re.sub(r'{% hint style="(\w+)" %}\n(.*?)\n{% endhint %}', hint, md, flags=re.S)
    def fig(m):
        src = os.path.join(SRC, m.group(1))
        cap = m.group(2)
        capp = f'<p class="figcap">{cap}</p>' if cap else ""
        return f'<div class="figure"><div class="chartbox"><img src="file://{src}" alt="" style="width:100%"></div>{capp}</div>'
    md = re.sub(r'<figure><img src="([^"]+)" alt="[^"]*"><figcaption><p>(.*?)</p></figcaption></figure>', fig, md)
    return md

def section(fname: str, idx: int):
    md = open(os.path.join(SRC, fname), encoding="utf-8").read()
    title_line, body = md.split("\n", 1)
    m = re.match(r"#\s+(\S+)\s+(.*)", title_line)
    num, title = (m.group(1), m.group(2)) if m else ("", title_line.lstrip("# "))
    body = re.sub(r"^### ", "#### ", body, flags=re.M)
    body = re.sub(r"^## ", "### ", body, flags=re.M)
    h = markdown.markdown(gitbook_to_md(body), extensions=["tables", "fenced_code", "md_in_html"])
    h = re.sub(r'<td style="text-align: right;">', '<td class="r">', h)
    h = re.sub(r'<th style="text-align: right;">', '<th class="r">', h)
    h = re.sub(r' style="text-align: (?:left|center);"', "", h)
    cls = ' class="estimate-zone"' if num.startswith("G") else ""
    return num, title, f'<section id="ch{idx}"{cls}>\n<h2><span class="n">{html.escape(num)}</span>{html.escape(title)}</h2>\n{h}\n</section>'

def main():
    parts, toc = [], []
    sub_re = re.compile(r"^((?:\d+[A-Z]?(?:\.\d+)*|[A-G](?:-\d+)?))\.?\s+(.*)$")
    for i, f in enumerate(chapters(), 1):
        num, title, sec = section(f, i)
        data_title = (num + " · " if num else "") + title
        sec = sec.replace("<h2>", f'<h2 data-title="{html.escape(data_title)}">', 1)
        toc.append(f'<li class="ch"><a href="#ch{i}"><span class="no">{html.escape(num)}</span>'
                   f'<span class="t">{html.escape(title)}</span><span class="dots"></span></a></li>')
        k = 0
        def h3(m):
            nonlocal k
            k += 1
            hid = f"ch{i}-s{k}"
            text = html.unescape(re.sub(r"<[^>]+>", "", m.group(1))).strip()
            sm = sub_re.match(text)
            sno, st = (sm.group(1), sm.group(2)) if sm else ("", text)
            toc.append(f'<li class="sub"><a href="#{hid}"><span class="no">{html.escape(sno)}</span>'
                       f'<span class="t">{html.escape(st)}</span><span class="dots"></span></a></li>')
            return f'<h3 id="{hid}">{m.group(1)}</h3>'
        parts.append(re.sub(r"<h3>(.*?)</h3>", h3, sec, flags=re.S))
    logo = "data:image/png;base64," + base64.b64encode(open(LOGO, "rb").read()).decode()
    if EN:
        tag = "Place Your Order. Keep Your Keys."
        meta = [("Version", "1.1 · English"), ("Token", "OXLY · BEP-20 on BNB Smart Chain"),
                ("Networks", "BNB Smart Chain · Arbitrum · Solana"), ("Token Generation Event", "When airdrop session 1 claims open")]
        legal = ("This document is for informational purposes only and is not an offer, solicitation, or recommendation in respect "
                 "of any asset, nor investment, legal, tax, or financial advice. Scenarios and figures are illustrative, not "
                 "predictions or promises. Read Section 17 before using the platform or acquiring OXLY. This English version is the "
                 "authoritative version.")
        toc_title = "Contents"
    else:
        tag = 'Place Your Order. Keep Your Keys.<br><span style="opacity:.75">Pasang Order Anda. Pegang Kunci Anda.</span>'
        meta = [("Versi", "1.1 · Bahasa Indonesia"), ("Token", "OXLY · BEP-20 di BNB Smart Chain"),
                ("Jaringan", "BNB Smart Chain · Arbitrum · Solana"), ("Token Generation Event", "Saat klaim airdrop sesi 1 dibuka")]
        legal = ("Dokumen ini hanya untuk tujuan informasi dan bukan penawaran, ajakan, atau rekomendasi atas aset apa pun, "
                 "serta bukan nasihat investasi, hukum, pajak, atau keuangan. Skenario dan angka di dalamnya bersifat ilustratif, bukan "
                 "prediksi atau janji. Bacalah Bab 17 sebelum memakai platform atau memperoleh OXLY. Jika ada perbedaan dengan versi "
                 "bahasa Inggris, versi bahasa Inggris yang berlaku.")
        toc_title = "Daftar Isi"
    meta_html = "".join(f"<div><small>{k}</small>{v}</div>" for k, v in meta)
    runhead = f'<div class="runhead"><img src="{logo}" alt="">OXLY</div>'
    css = CSS.replace("ESTIMASI — BUKAN JAMINAN HARGA", "ESTIMATE — NOT A PRICE GUARANTEE") if EN else CSS
    out = f"""<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<title>Whitepaper Oxly</title>
<style>{css}</style>
<script>window.PagedConfig = {{ auto: false }};</script>
<script src="https://cdn.jsdelivr.net/npm/pagedjs@0.4.3/dist/paged.polyfill.min.js"></script>
</head>
<body>
<div class="cover"><div class="in">
  <div class="logo"><img src="{logo}" alt=""><div><div class="w">OXLY</div><div class="s">EXCHANGE</div></div></div>
  <h1>Whitepaper<br><span>Oxly</span></h1>
  <p class="tag">{tag}</p>
  <div class="meta">{meta_html}</div>
  <p class="legal">{legal}</p>
</div></div>
<div class="toc">{runhead}<h2 data-title="{toc_title}">{toc_title}</h2><ol class="toc-list">{''.join(toc)}</ol></div>
{''.join(parts)}
<script>
window.addEventListener('load', async () => {{
  await document.fonts.ready;
  await window.PagedPolyfill.preview();
  window.__pagedDone = true;
}});
</script>
</body>
</html>"""
    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    open(OUT, "w", encoding="utf-8").write(out)
    print(f"wrote {OUT} ({len(parts)} chapters)")

main()
