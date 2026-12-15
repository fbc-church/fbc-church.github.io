# Builds confession.html from the public-domain Wikisource text of the 1689 Confession.
import re, html, sys
src, out = sys.argv[1], sys.argv[2]
w = open(src).read()
body = w[w.index('==Chapter 1'):w.index('{{PD-old}}')]
fixes = []
def fix(old, new, why):
    global body
    n = body.count(old)
    assert n >= 1, old
    body = body.replace(old, new); fixes.append((old, new, why, n))
fix('The Song of Solomen', 'The Song of Solomon', 'spelling')
for a in ['Psalms 76;10', 'Hebrews 11;6', 'Galatians 4;4', 'Colossians 2;12']:
    fix(a, a.replace(';', ':'), 'semicolon for colon')
fix('( Psalms 24:4 ) (Ps. 24:4)', '( Psalms 24:4 )', 'duplicate reference removed')
fix('[http://www.biblegateway.com/passage/?search=Luke%2024:6,39;&version=9; Luke 24:6, 39]', 'Luke 24:6, 39', 'stray web link removed')

def esc(t): return html.escape(t, quote=False)
def inline(t):
    t = esc(t)
    t = re.sub(r"'''(.+?)'''", r'<b>\1</b>', t)
    t = re.sub(r"''(.+?)''", r'<i>\1</i>', t)
    return t

# References that point to verses that do not exist are kept out of the
# Blue Letter Bible pop-ups (class noTag) until the elders check them.
NOT_IN_SCRIPTURE = ['Psalms 1:21']
def proof_html(t):
    t = esc(t)
    for r in NOT_IN_SCRIPTURE:
        t = t.replace(r, f'<span class="noTag">{r}</span>')
    return t

chapters = []
for m in re.finditer(r'^==(.+?)==\s*$(.*?)(?=^==|\Z)', body, re.M | re.S):
    chapters.append((m.group(1).strip(), m.group(2).strip()))

toc, parts = [], []
for title, txt in chapters:
    mm = re.match(r'Chapter (\d+): (.+)', title)
    if mm:
        num, name = mm.group(1), mm.group(2)
        cid = f'chapter-{num}'
        toc.append(f'<li><a href="#{cid}"><span>{num}</span>{esc(name)}</a></li>')
        head = f'<h2 id="{cid}"><span class="ch-num">Chapter {num}</span>{esc(name)}</h2>'
    else:
        cid = 'signatories'; name = title
        toc.append(f'<li><a href="#{cid}"><span></span>{esc(name)}</a></li>')
        head = f'<h2 id="{cid}">{esc(name)}</h2>'
    blocks = [b.strip() for b in re.split(r'\n\s*\n', txt) if b.strip()]
    htmlb = []
    names = []
    for b in blocks:
        lines = [l.strip() for l in b.split('\n') if l.strip()]
        if all(l.startswith('*') for l in lines):
            names += [l.lstrip('* ') for l in lines]; continue
        para = []; proofs = []
        for l in lines:
            if l.startswith('(') and l.endswith(')'): proofs.append(l[1:-1].strip())
            else: para.append(l)
        p = ' '.join(para)
        pm = re.match(r'(\d+)\.\s+(.*)', p)
        if pm and mm:
            pid = f'{cid}-{pm.group(1)}'
            htmlb.append(f'<p id="{pid}" class="para"><a class="pnum" href="#{pid}">{mm.group(1)}.{pm.group(1)}</a> {inline(pm.group(2))}</p>')
        elif p and mm and not any('class="para"' in h and 'id=' in h for h in htmlb):
            pid = f'{cid}-1'
            htmlb.append(f'<p id="{pid}" class="para"><a class="pnum" href="#{pid}">{mm.group(1)}.1</a> {inline(p)}</p>')
        elif p:
            htmlb.append(f'<p class="para">{inline(p)}</p>')
        for pr in proofs:
            htmlb.append(f'<p class="proofs">{proof_html(pr)}</p>')
    if names:
        htmlb.append('<ul class="signatories">' + ''.join(f'<li>{esc(n)}</li>' for n in names) + '</ul>')
    parts.append(f'<section class="chapter" aria-labelledby="{cid}">\n{head}\n' + '\n'.join(htmlb) + '\n<p class="top"><a href="#contents">Back to chapters</a></p>\n</section>')

fixnote = 'the spelling “Solomen” was corrected to “Solomon” (1.2); four Scripture references written with a semicolon in place of a colon were corrected (for example “Hebrews 11;6” to “Hebrews 11:6”); a duplicated reference was removed from the proofs of 23.4; a web link in the proofs of 30.6 was replaced by the reference itself'

page = f'''---
layout: default
title: The 1689 Baptist Confession of Faith
permalink: /confession/
section: /what-we-believe/
description: "The full text of the Second London Baptist Confession of Faith (1689), with Scripture proofs."
---
{{%- comment -%}}
  GENERATED FILE. The Confession text is public domain (1689). Source:
  Wikisource, "1689 Baptist Confession of Faith" (marked PD-old).
  Corrections made: {fixnote}
  Do not edit by hand.
{{%- endcomment -%}}
{{% include page-hero.html slot="confession" title="The 1689 Baptist Confession of Faith" %}}

<section class="confession">
  <div class="in narrow">
    <nav id="contents" class="toc" aria-label="Chapters">
      <h2>Chapters</h2>
      <ol>
        {''.join(toc)}
      </ol>
    </nav>
    {''.join(parts)}
    <p class="source">Text: the Second London Baptist Confession of Faith (1689), which is in the public domain, from <a href="https://en.wikisource.org/wiki/1689_Baptist_Confession_of_Faith" rel="noopener">Wikisource</a>. Corrections: {fixnote}. Scripture pop-ups are provided by Blue Letter Bible. A modern English edition of the Confession is published by <a href="https://founders.org/library-book/1689-confession/" rel="noopener">Founders Ministries</a>.</p>
  </div>
</section>
'''
open(out, 'w').write(page)
