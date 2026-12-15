# Builds constitution.html from the church's Word file, word for word.
# Usage (on a Mac): python3 tools/build_constitution.py tools/Freedom-Baptist-Constitution.docx constitution.html
import re, html, subprocess, sys, tempfile, os
src, out = sys.argv[1], sys.argv[2]
tmp = tempfile.mktemp(suffix='.html')
subprocess.run(['textutil', '-convert', 'html', '-output', tmp, src], check=True)
s = open(tmp, encoding='utf-8').read(); os.remove(tmp)
struck = set(re.findall(r'span\.(s\d+)\s*\{[^}]*line-through', s))
body = s[s.index('<body>') + 6: s.index('</body>')]

def clean(inner):
    # struck-through text -> <del>, drop other spans, keep <b>/<i>
    def rep(m):
        cls, txt = m.group(1), m.group(2)
        if cls in struck and re.sub(r'<[^>]+>|\s|&nbsp;|\xa0', '', txt): return f'<del>{txt}</del>'
        return txt
    for _ in range(3):
        inner = re.sub(r'<span class="([\w-]+)">((?:(?!<span).)*?)</span>', rep, inner, flags=re.S)
    inner = inner.replace('\xa0', ' ').replace('<br>', '')
    inner = re.sub(r'<b>\s*</b>', '', inner)
    inner = re.sub(r'</b>\s*<b>', ' ', inner)
    inner = re.sub(r'</i>\s*<i>', ' ', inner)
    return re.sub(r'\s+', ' ', inner).strip()

def text(inner): return html.unescape(re.sub(r'<[^>]+>', '', inner)).strip()
def slug(t): return re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')

items = re.findall(r'<(p|li) class="(\w+)">(.*?)</\1>|<(/?ul)[^>]*>', body, re.S)
outp, toc = [], []
part = 'constitution'
pending_title = None
for tag, cls, inner, ul in items:
    if ul == 'ul': outp.append('<ol>'); continue
    if ul == '/ul': outp.append('</ol>'); continue
    c = clean(inner); t = text(c)
    if not t: continue
    heading = cls in ('p1', 'p7') and c.startswith('<b>')
    if heading:
        if t.startswith('CONSTITUTION OF'): continue
        if t == 'OF FREEDOM, NEW YORK': continue
        if t.startswith('BYLAWS OF'):
            part = 'bylaws'; hid = 'bylaws'
            outp.append(f'<h2 id="{hid}" class="part">Bylaws of Freedom Baptist Church: A Reformed Fellowship of Freedom, New York</h2>')
            toc.append(('part', 'Bylaws', hid)); continue
        hid = ('bylaws-' if part == 'bylaws' else '') + slug(t)[:40]
        outp.append(f'<h2 id="{hid}">{html.escape(t)}</h2>')
        toc.append(('item', t, hid)); continue
    if tag == 'li':
        outp.append(f'<li>{c}</li>'); continue
    klass = {'p4': 'indent', 'p9': 'indent2', 'p1': 'center'}.get(cls, '')
    outp.append(f'<p{" class=%s" % chr(34)+klass+chr(34) if klass else ""}>{c}</p>')

def toc_html():
    h = ['<ol class="toc-list">']
    for kind, t, hid in toc:
        if kind == 'part': h.append(f'</ol><h3>Bylaws</h3><ol class="toc-list">'); continue
        h.append(f'<li><a href="#{hid}">{html.escape(t)}</a></li>')
    h.append('</ol>'); return ''.join(h)

page = f'''---
layout: default
title: Constitution and Bylaws
permalink: /constitution/
section: /what-we-believe/
description: "The Constitution and Bylaws of Freedom Baptist Church: A Reformed Fellowship of Freedom, New York."
---
{{%- comment -%}}
  GENERATED FILE from tools/Freedom-Baptist-Constitution.docx (the church's
  own Word file), word for word. Struck-through text in the Word file is shown
  struck through. To update: replace the Word file and run tools/build_constitution.py.
{{%- endcomment -%}}
{{% include page-hero.html slot="constitution" title="Constitution and Bylaws" sub="Freedom Baptist Church: A Reformed Fellowship of Freedom, New York" %}}

<section class="document">
  <div class="in narrow">
    <nav id="contents" class="toc" aria-label="Contents">
      <h2>Constitution</h2>
      {toc_html()}
    </nav>
    <p class="download"><a class="more" href="{{{{ '/documents/Freedom-Baptist-Constitution.pdf' | relative_url }}}}">Download as a PDF</a></p>
    {chr(10).join(outp)}
  </div>
</section>
'''
open(out, 'w', encoding='utf-8').write(page)
print(len(outp), 'blocks,', len(toc), 'headings,', page.count('<del>'), 'struck')
