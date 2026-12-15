# Tools (for the website caretaker)

Two pages are made by scripts, not typed by hand. Do not edit `confession.html`
or `constitution.html` directly: your changes would be lost the next time
someone runs the script.

## Constitution and Bylaws (`/constitution/`)

The page is made from `Freedom-Baptist-Constitution.docx`, the church's own Word
file, word for word. Text that is struck through in the Word file stays struck
through on the page.

When the church amends the constitution:

1. Replace `tools/Freedom-Baptist-Constitution.docx` with the new Word file
   (keep the same name).
2. On a Mac, in the `freedom-baptist-site` folder, run:
   `python3 tools/build_constitution.py tools/Freedom-Baptist-Constitution.docx constitution.html`
3. Also replace the PDF in `documents/Freedom-Baptist-Constitution.pdf`.

## 1689 Baptist Confession of Faith (`/confession/`)

The page is made from `confession-1689-wikisource.wiki`, a copy of the public
domain text on Wikisource
(https://en.wikisource.org/wiki/1689_Baptist_Confession_of_Faith).
The original 1689 wording is public domain, so it may be published freely.
The script fixes a few small typing errors in that copy and lists them at the
bottom of the page. It should never need to be run again.

The Scripture references under each paragraph are plain text. Blue Letter
Bible's ScriptTagger (switched on in the forms) turns them into links with a
verse pop-up, like every other Bible reference on the site.

```
python3 tools/build_confession.py tools/confession-1689-wikisource.wiki confession.html
```

Do not replace it with a modern English edition (for example the Founders
Ministries edition) unless the publisher gives written permission: modern
editions are under copyright.

## The Baptist Catechism (`/catechism/`)

The page is made from `baptist-catechism-1695.json`: the 1695 printing of the
Baptist Catechism (the earliest surviving edition, held by the British Library),
which is public domain. The transcription comes from the Creeds.json project
(https://github.com/NonlinearFruit/Creeds.json). Spelling and capitals are
kept as printed in 1695.

```
python3 tools/build_catechism.py tools/baptist-catechism-1695.json catechism.html
```

The sentence at the top of the page is editable in the forms (Visitor text →
Catechism introduction).

## Contact page map (`media/map-freedom.jpg`)

Made once by `make_map.py` from OpenStreetMap. Only needed again if the church
moves. Keep the "© OpenStreetMap contributors" credit on the page.

