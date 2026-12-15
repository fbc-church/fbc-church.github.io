# Builds catechism.html from tools/baptist-catechism-1695.json, word for word.
# Source: the 1695 Baptist Catechism (earliest surviving edition, British Library),
# public domain, transcribed by the Creeds.json project:
# https://github.com/NonlinearFruit/Creeds.json/blob/master/creeds/1695_baptist_catechism.json
# Usage: python3 tools/build_catechism.py tools/baptist-catechism-1695.json catechism.html
import json, re, html, sys
src, out = sys.argv[1], sys.argv[2]
BOOKS = {'Gen':'Genesis','Exod':'Exodus','Lev':'Leviticus','Num':'Numbers','Deut':'Deuteronomy','Josh':'Joshua','Judg':'Judges','Ruth':'Ruth','1Sam':'1 Samuel','2Sam':'2 Samuel','1Kgs':'1 Kings','2Kgs':'2 Kings','1Chr':'1 Chronicles','2Chr':'2 Chronicles','Ezra':'Ezra','Neh':'Nehemiah','Esth':'Esther','Job':'Job','Ps':'Psalm','Prov':'Proverbs','Eccl':'Ecclesiastes','Song':'Song of Solomon','Isa':'Isaiah','Jer':'Jeremiah','Lam':'Lamentations','Ezek':'Ezekiel','Dan':'Daniel','Hos':'Hosea','Joel':'Joel','Amos':'Amos','Obad':'Obadiah','Jonah':'Jonah','Mic':'Micah','Nah':'Nahum','Hab':'Habakkuk','Zeph':'Zephaniah','Hag':'Haggai','Zech':'Zechariah','Mal':'Malachi','Matt':'Matthew','Mark':'Mark','Luke':'Luke','John':'John','Acts':'Acts','Rom':'Romans','1Cor':'1 Corinthians','2Cor':'2 Corinthians','Gal':'Galatians','Eph':'Ephesians','Phil':'Philippians','Col':'Colossians','1Thess':'1 Thessalonians','2Thess':'2 Thessalonians','1Tim':'1 Timothy','2Tim':'2 Timothy','Titus':'Titus','Phlm':'Philemon','Heb':'Hebrews','Jas':'James','1Pet':'1 Peter','2Pet':'2 Peter','1John':'1 John','2John':'2 John','3John':'3 John','Jude':'Jude','Rev':'Revelation'}

def one(r):
    """'Rom.1.19-Rom.1.20' -> 'Romans 1:19-20'"""
    parts = r.split('-')
    b, c, v = (parts[0].split('.') + [None, None])[:3]
    name = BOOKS[b]
    if v is None: return f'{name} {c}'
    s = f'{name} {c}:{v}'
    if len(parts) > 1:
        b2, c2, v2 = parts[1].split('.')
        s += f'-{v2}' if c2 == c else f'-{c2}:{v2}'
    return s

def refs(lst):
    out = []
    for r in lst:
        out += [one(x) for x in r.split(',')]
    return '; '.join(out)

d = json.load(open(src, encoding='utf-8'))
items = []
for q in d['Data']:
    n = q['Number']
    ans = re.sub(r'\s*\[\d+\]', '', q['AnswerWithProofs']).strip()
    proofs = '; '.join(refs(p['References']) for p in q.get('Proofs', []))
    items.append(f'''<li id="q{n}" class="qa">
  <p class="q"><a class="qnum" href="#q{n}">Q. {n}</a> {html.escape(q['Question'])}</p>
  <p class="a"><span class="alabel">A.</span> {html.escape(ans)}</p>
  {f'<p class="proofs">{html.escape(proofs)}</p>' if proofs else ''}
</li>''')

grid = ''.join(f'<li><a href="#q{q["Number"]}" aria-label="Question {q["Number"]}: {html.escape(q["Question"], quote=True)}">{q["Number"]}</a></li>' for q in d['Data'])
page = f'''---
layout: default
title: The Baptist Catechism
permalink: /catechism/
section: /what-we-believe/
description: "The Baptist Catechism (Keach's Catechism), 1695 edition, with Scripture proofs."
---
{{%- comment -%}}
  GENERATED FILE from tools/baptist-catechism-1695.json by tools/build_catechism.py.
  Do not edit by hand. See tools/README.md.
{{%- endcomment -%}}
{{% include page-hero.html slot="catechism" title="The Baptist Catechism" sub="Sometimes called Keach's Catechism" %}}

<section class="catechism">
  <div class="cat-layout">
    <div class="cat-main">
      <p class="lead">{{{{ site.data.text.catechism_intro }}}}</p>
      <ol class="qas">
{chr(10).join(items)}
      </ol>
      <p class="source">Text: <i>The Baptist Catechism</i>, from the 1695 printing, the earliest surviving edition (British Library), which is in the public domain. Transcription from the <a href="https://github.com/NonlinearFruit/Creeds.json" rel="noopener">Creeds.json</a> project. Spelling and capitals are as printed in 1695.</p>
    </div>
    <nav class="qnav noTag" id="qnav" aria-label="Questions">
      <div class="qnav-head"><h2>Questions</h2><button type="button" class="qnav-close" aria-label="Close the list of questions">✕</button></div>
      <ol class="qgrid">{grid}</ol>
    </nav>
  </div>
  <button type="button" class="qnav-open noTag" aria-controls="qnav" aria-expanded="false">Questions</button>
</section>
'''
open(out, 'w', encoding='utf-8').write(page)
print(len(items), 'questions')
