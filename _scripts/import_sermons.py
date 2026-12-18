#!/usr/bin/env python3
"""Add new sermons from the church's YouTube channel to _data/sermons.yml.

Run by the GitHub Action in .github/workflows/sermons.yml every night, so the
Sermons page fills itself. It only ever ADDS sermons: titles, series, preacher
and anything else corrected by hand in Pages CMS are never overwritten.
Uses only the Python standard library.

Usage: python3 import_sermons.py path/to/_data/sermons.yml
"""
import re
import sys
import urllib.request
import xml.etree.ElementTree as ET
from datetime import datetime, timedelta
from zoneinfo import ZoneInfo

CHANNEL_ID = "UCf_sQnZMddW3t73GWWN9Hcw"
FEED = "https://www.youtube.com/feeds/videos.xml?channel_id=" + CHANNEL_ID
NS = {"a": "http://www.w3.org/2005/Atom", "yt": "http://www.youtube.com/xml/schemas/2015"}

BOOKS = ["Genesis", "Exodus", "Leviticus", "Numbers", "Deuteronomy", "Joshua", "Judges", "Ruth",
         "1 Samuel", "2 Samuel", "1 Kings", "2 Kings", "1 Chronicles", "2 Chronicles", "Ezra",
         "Nehemiah", "Esther", "Job", "Psalms", "Psalm", "Proverbs", "Ecclesiastes", "Song of Solomon",
         "Isaiah", "Jeremiah", "Lamentations", "Ezekiel", "Daniel", "Hosea", "Joel", "Amos", "Obadiah",
         "Jonah", "Micah", "Nahum", "Habakkuk", "Zephaniah", "Haggai", "Zechariah", "Malachi",
         "Matthew", "Mark", "Luke", "John", "Acts", "Romans", "1 Corinthians", "2 Corinthians",
         "Galatians", "Ephesians", "Philippians", "Colossians", "1 Thessalonians", "2 Thessalonians",
         "1 Timothy", "2 Timothy", "Titus", "Philemon", "Hebrews", "James", "1 Peter", "2 Peter",
         "1 John", "2 John", "3 John", "Jude", "Revelation"]
# Common misspellings seen in video titles.
FIXES = {"Ecclesiasties": "Ecclesiastes", "Ecclesiates": "Ecclesiastes", "Phillipians": "Philippians"}
LIVE = re.compile(r"^.*?\bis live!?\s*", re.I)


def clean_title(title):
    for wrong, right in FIXES.items():
        title = title.replace(wrong, right)
    title = LIVE.sub("", title).strip(" |-–—")
    return title


def find_passage(title):
    """Return (book, passage) found in a title such as 'John 6:15-28 The Lord of the Storm'."""
    for book in sorted(BOOKS, key=len, reverse=True):
        m = re.search(r"(?<![\w])" + re.escape(book) + r"(?:\s+(\d+(?:\s*[:.]\s*\d+)?(?:\s*[-–—]\s*\d+(?::\d+)?)?))?(?![\w])", title)
        if m:
            name = "Psalms" if book == "Psalm" else book
            ref = (book + " " + re.sub(r"\s+", "", m.group(1)).replace("-", "–").replace("—", "–")) if m.group(1) else ""
            return name, ref
    return "", ""


def q(value):
    """Quote a value for YAML."""
    return '"' + str(value).replace("\\", "\\\\").replace('"', '\\"') + '"'


def read_existing(path):
    try:
        with open(path, encoding="utf-8") as f:
            text = f.read()
    except FileNotFoundError:
        return "", set()
    return text, set(re.findall(r"^\s*-?\s*id:\s*\"?([\w-]{11})\"?", text, re.M))


def main(path):
    text, known = read_existing(path)
    with urllib.request.urlopen(urllib.request.Request(FEED, headers={"User-Agent": "church-website-sermon-import"}), timeout=30) as r:
        root = ET.fromstring(r.read())
    new = []
    for entry in root.findall("a:entry", NS):
        vid = entry.findtext("yt:videoId", namespaces=NS)
        if not vid or vid in known:
            continue
        raw = entry.findtext("a:title", namespaces=NS) or ""
        published = entry.findtext("a:published", namespaces=NS) or ""
        # YouTube gives UTC; a Sunday-evening upload is still Sunday in Freedom, NY.
        # Uploads that finish after midnight belong to the Sunday before.
        date = ""
        if published:
            local = datetime.fromisoformat(published).astimezone(ZoneInfo("America/New_York"))
            if local.hour < 6:
                local = local - timedelta(hours=6)
            date = local.strftime("%Y-%m-%d")
        title = clean_title(raw)
        book, passage = find_passage(title)
        if not title:
            title = "Lord’s Day Worship"
        # A title that is only the passage reads better as "John 5:1–18".
        if passage and title.replace("—", "–").replace("-", "–").replace(" ", "") == passage.replace(" ", ""):
            title = passage
        new.append((date, vid, title, book, passage))
    if not new:
        print("No new sermons.")
        return
    if not text.strip():
        text = ("# Sermons on the Sermons page. New videos are added automatically every night\n"
                "# from YouTube. Correct a title, series or preacher here (Pages CMS: \"Sermons\");\n"
                "# the automatic import never changes a sermon once it is listed.\n"
                "# Set hide: true for a video that is not a sermon.\n"
                "sermons:\n")
    lines = []
    for date, vid, title, book, passage in sorted(new):
        lines += [f"  - id: {q(vid)}", f"    date: {date}", f"    title: {q(title)}",
                  f"    passage: {q(passage)}", f"    book: {q(book)}", f"    series: {q(book)}",
                  '    preacher: ""', "    hide: false"]
    text = text.rstrip("\n") + "\n" + "\n".join(lines) + "\n"
    if "sermons: []" in text:
        text = text.replace("sermons: []\n", "sermons:\n")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Added {len(new)} sermon(s).")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "_data/sermons.yml")
