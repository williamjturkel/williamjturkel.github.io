#!/usr/bin/env python3
"""Build the archive of the blog at williamjturkel.wordpress.com/updates/.

Usage:
    python3 williamjturkel/_tools/build_wp_archive.py fetch   # posts JSON -> williamjturkel/_tools/feed/
    python3 williamjturkel/_tools/build_wp_archive.py images  # copy post images to williamjturkel/images/
    python3 williamjturkel/_tools/build_wp_archive.py build   # write posts/*.md and README.md
    python3 williamjturkel/_tools/build_wp_archive.py index   # only rewrite README.md from posts/

Only blog posts are archived, not the site's pages (courses, code, etc.).
It works like blog/_tools/build_blog_archive.py and reuses its Markdown
converter: each post becomes posts/YYYYMMDD-slug.md, every hyperlink
becomes a numbered footnote showing the original URL as plain text,
images point to local copies in images/, code becomes fenced blocks, and
each post ends with Previous/Next links.

Posts added by hand later (see ADDING-POSTS.md) are left alone by
`build`, and `index` / `build` list them in README.md too: the index is
made from the files in posts/, not from the WordPress feed.
"""

import html
import json
import re
import sys
import urllib.request
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse, parse_qs

from bs4 import BeautifulSoup

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
REPO = ROOT.parent
sys.path.insert(0, str(REPO / "blog" / "_tools"))
from build_blog_archive import (FootnoteConverter, code_text, fenced,  # noqa: E402
                                protect_liquid, escape_pipes, md_text,
                                nav_link)

SITE = "williamjturkel.wordpress.com"
API = f"https://public-api.wordpress.com/rest/v1.1/sites/{SITE}/posts/"
FEED = HERE / "feed" / "posts.json"
POSTS_DIR = ROOT / "posts"
IMAGES_DIR = ROOT / "images"
IMAGE_MANIFEST = HERE / "images.json"     # image URL in post -> local file
FIRST, LAST = 2011, 2021                   # years of the WordPress blog
HIDDEN_LABELS = {"Uncategorized"}


# ---------------------------------------------------------------- fetching

def fetch():
    FEED.parent.mkdir(exist_ok=True)
    posts, page = [], 1
    while True:
        url = f"{API}?number=100&page={page}&status=publish&order=DESC"
        with urllib.request.urlopen(url, timeout=60) as r:
            data = json.load(r)
        if not data["posts"]:
            break
        posts += data["posts"]
        if len(posts) >= data["found"]:
            break
        page += 1
    FEED.write_text(json.dumps({"found": len(posts), "posts": posts},
                               ensure_ascii=False, indent=1))
    print(f"{len(posts)} posts")


def load_entries():
    posts = []
    for p in json.loads(FEED.read_text())["posts"]:
        if p.get("type", "post") != "post" or p.get("status") != "publish":
            continue
        labels = set(p.get("categories", {})) | set(p.get("tags", {}))
        posts.append({
            "title": html.unescape(p["title"]).strip() or "(untitled)",
            "published": datetime.fromisoformat(p["date"]),
            "url": p["URL"],
            "slug": p["slug"],
            "labels": sorted(labels - HIDDEN_LABELS),
            "html": p["content"],
        })
    posts.sort(key=lambda p: p["published"], reverse=True)
    return posts


def stem(post):
    slug = re.sub(r"[^a-z0-9]+", "-", post["slug"].lower()).strip("-")
    return f"{post['published']:%Y%m%d}-{slug or 'post'}"


def image_sources(html_text):
    """Yield (img src, URL of the full-size original) for each image."""
    for img in BeautifulSoup(html_text, "lxml").find_all("img"):
        src = (img.get("src") or "").strip()
        if src.startswith("http"):
            orig = img.get("data-orig-file") or src.split("?")[0]
            yield src, orig


def fetch_images():
    IMAGES_DIR.mkdir(exist_ok=True)
    manifest = json.loads(IMAGE_MANIFEST.read_text()) if IMAGE_MANIFEST.exists() else {}
    failed = 0
    for post in load_entries():
        for i, (src, orig) in enumerate(image_sources(post["html"]), 1):
            if src in manifest and (IMAGES_DIR / manifest[src]).exists():
                continue
            data = ctype = None
            for url in dict.fromkeys([orig, src]):
                try:
                    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
                    with urllib.request.urlopen(req, timeout=60) as r:
                        data, ctype = r.read(), r.headers.get_content_type()
                    if ctype.startswith("image/"):
                        break
                    data = None
                except Exception as err:
                    print(f"  failed {url}: {err}")
            if data is None:
                failed += 1
                continue
            ext = {"image/jpeg": ".jpg", "image/png": ".png", "image/gif": ".gif"}.get(
                ctype) or Path(urlparse(orig).path).suffix.lower() or ".jpg"
            name = f"{stem(post)}-{i}{ext}"
            (IMAGES_DIR / name).write_bytes(data)
            manifest[src] = name
            print(f"saved {name}")
    IMAGE_MANIFEST.write_text(json.dumps(manifest, indent=1, sort_keys=True) + "\n")
    print(f"{len(manifest)} images saved, {failed} failed")


# ---------------------------------------------------------------- converting

class WPConverter(FootnoteConverter):
    """The Blogger converter, plus WordPress's code blocks, image links
    and video embeds."""

    def convert_a(self, el, text, *args, **kwargs):
        href = (el.get("href") or "").strip()
        # A link around a picture that only opens the full-size copy:
        # keep the picture, drop the link. Links elsewhere (Flickr, a
        # video page) are kept as a footnote after the picture.
        if el.find("img") and not el.get_text(strip=True):
            if "/wp-content/uploads/" in href or not href.startswith("http"):
                return text
            return f"{text.strip()}[^{self.note_for(href)}]"
        return super().convert_a(el, text, *args, **kwargs)

    def convert_pre(self, el, text, *args, **kwargs):
        # SyntaxHighlighter blocks: <pre class="brush: bash; ...">
        m = re.search(r"brush:\s*([\w+-]+)", " ".join(el.get("class", [])))
        lang = (m.group(1) if m else "").lower()
        lang = {"plain": "", "text": "", "shell": "bash", "xml": "xml"}.get(lang, lang)
        return fenced(code_text(el).replace("\r", ""), lang)

    def convert_iframe(self, el, text, *args, **kwargs):
        src = html.unescape(el.get("src") or "")
        m = re.search(r"youtube\.com/embed/([\w-]+)", src)
        url = f"https://www.youtube.com/watch?v={m.group(1)}" if m else src.split("?")[0]
        label = "Watch the video on YouTube" if m else "Embedded content"
        return f"\n\n_{label}_[^{self.note_for(url)}]\n\n"

    def convert_figcaption(self, el, text, *args, **kwargs):
        return f"\n\n_{text.strip()}_\n\n" if text.strip() else ""


def convert(post, images=None):
    soup = BeautifulSoup(post["html"], "lxml")
    conv = WPConverter(images=images, date=None, heading_style="ATX", bullets="*",
                       escape_underscores=True, escape_asterisks=True)
    body = conv.convert_soup(soup)
    body = body.replace("\r", "")
    body = re.sub(r"[ \t]+\n", lambda m: "  \n" if m.group(0).startswith("  ") else "\n", body)
    body = re.sub(r"\n[ \t]+(?=\n)", "\n", body)
    body = re.sub(r"\n{3,}", "\n\n", body).strip()
    body = escape_pipes(body)
    return body, conv.notes


def write_post(post, filename, older=None, newer=None, images=None):
    body, notes = convert(post, images)
    date = post["published"]
    meta = [f"_{date:%B} {date.day}, {date:%Y}_"]
    if post["labels"]:
        meta.append("_Labels: " + ", ".join(post["labels"]) + "_")
    meta.append(f"Originally published at `{post['url']}`")
    lines = [f"# {md_text(post['title'])}", "", "  \n".join(meta), "",
             protect_liquid(body), "", "---", ""]
    nav = [x for x in (nav_link("Previous", older), nav_link("Next", newer)) if x]
    nav.append("[Back to the blog archive](../README.md)")
    lines += ["  \n".join(nav), ""]
    lines += [f"[^{i}]: `{url}`" for i, url in enumerate(notes, 1)]
    (POSTS_DIR / filename).write_text("\n".join(lines).rstrip() + "\n")


# ---------------------------------------------------------------- index

def read_post_file(path):
    """(date, title) of a post file: the date comes from the file name
    (YYYYMMDD-...), the title from its first '# ' line (already Markdown)."""
    m = re.match(r"(\d{8})-", path.name)
    if not m:
        return None
    first = next((l for l in path.read_text().splitlines() if l.startswith("# ")), "# (untitled)")
    title = first[2:].strip()
    return datetime.strptime(m.group(1), "%Y%m%d"), title


def write_index():
    entries = [(e, p.name) for p in POSTS_DIR.glob("*.md") if (e := read_post_file(p))]
    entries.sort(key=lambda x: (x[0][0].date(), x[1]), reverse=True)
    out = [
        "# Updates",
        "",
        f"From {FIRST} to {LAST} I kept a blog in the _Updates_ section of my "
        f"website at `https://{SITE}/updates/`. This page archives those posts, "
        "newest first. Each post has been converted to Markdown, and its "
        "hyperlinks are given as numbered footnotes showing the original URL "
        "(some of which no longer work).",
        "",
        "[Back to the home page](../README.md)",
        "",
    ]
    year = None
    for (d, title), fname in entries:
        if d.year != year:
            out += ["", f"## {d.year}", ""]
            year = d.year
        out.append(f"* {d:%b} {d.day} &middot; [{title}](posts/{fname})")
    out.append("")
    (ROOT / "README.md").write_text("\n".join(out))
    print(f"indexed {len(entries)} posts")


def build():
    posts = load_entries()
    POSTS_DIR.mkdir(exist_ok=True)
    images = json.loads(IMAGE_MANIFEST.read_text()) if IMAGE_MANIFEST.exists() else {}
    generated = {stem(p) + ".md" for p in posts}
    # Posts added by hand are never rewritten, but they take part in the
    # Previous/Next links of the posts around them.
    by_hand = []
    for f in POSTS_DIR.glob("*.md"):
        if f.name not in generated and (e := read_post_file(f)):
            by_hand.append({"title": e[1], "published": e[0], "file": f.name})
    index = [(p, stem(p) + ".md") for p in posts] + [(p, p["file"]) for p in by_hand]
    # Same order as the index: by day, then file name.
    index.sort(key=lambda x: (x[0]["published"].date(), x[1]), reverse=True)
    # index is newest first: the "next" post is newer, "previous" is older.
    for i, (p, fname) in enumerate(index):
        if "file" in p:
            continue
        newer = index[i - 1] if i > 0 else None
        older = index[i + 1] if i + 1 < len(index) else None
        write_post(p, fname, older, newer, images)
    print(f"wrote {len(posts)} posts ({len(by_hand)} added by hand left as they are)")
    write_index()


if __name__ == "__main__":
    {"fetch": fetch, "images": fetch_images, "build": build, "index": write_index}[
        sys.argv[1] if len(sys.argv) > 1 else "build"]()
