"""check_site.py - checks a static portfolio site before you push it to GitHub Pages (Git and GitHub for Your Career, Lab 5).

  python check_site.py                 checks index.html (and every page it links to) in the current folder
  python check_site.py path/to/site    checks another folder

It reports: links and images that point to missing files, images without alt text, file names whose upper/lower
case does not match (works on Windows and macOS, breaks on GitHub Pages), large images, and sample text you
forgot to replace. Only the Python standard library is used. Exit code 1 if something is broken.
"""
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse

SAMPLE_TEXT = ["Alex Rivera", "alexrivera-cs", "YOUR-USERNAME", "FIRST LAST", "YOUR UNIVERSITY", "Example University", "example.com"]
BIG_IMAGE = 500_000      # bytes


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.refs, self.images_without_alt = [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        for key in ("href", "src"):
            if a.get(key):
                self.refs.append((tag, a[key]))
        if tag == "img" and not (a.get("alt") or "").strip():
            self.images_without_alt.append(a.get("src", "?"))


def exact_case_exists(root, rel):
    """True if every part of rel exists with exactly this upper/lower case (GitHub Pages is case-sensitive)."""
    here = root
    for part in Path(rel).parts:
        names = {p.name for p in here.iterdir()} if here.is_dir() else set()
        if part not in names:
            return False
        here = here / part
    return True


def main():
    root = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    todo, seen, errors, warnings = ["index.html"], set(), [], []
    if not (root / "index.html").exists():
        print(f"ERROR: no index.html in {root}: GitHub Pages shows a 404 page without it")
        return 1
    while todo:
        page = todo.pop()
        if page in seen:
            continue
        seen.add(page)
        text = (root / page).read_text(encoding="utf-8")
        p = Page()
        p.feed(text)
        for tag, ref in p.refs:
            url = urlparse(ref)
            if url.scheme or ref.startswith(("#", "mailto:", "//")):
                continue                                       # external links and anchors: not checked here
            rel = (Path(page).parent / unquote(url.path)).as_posix().lstrip("./") or "index.html"
            if rel.endswith("/"):
                rel += "index.html"
            target = root / rel
            if not target.exists():
                errors.append(f"{page}: <{tag}> points to {ref}, which does not exist")
            elif not exact_case_exists(root, rel):
                errors.append(f"{page}: {ref} differs from the file name in upper/lower case (breaks on GitHub Pages)")
            elif rel.endswith(".html"):
                todo.append(rel)
        for src in p.images_without_alt:
            warnings.append(f"{page}: image {src} has no alt text (screen readers and recruiters' tools need it)")
        for sample in SAMPLE_TEXT:
            n = text.count(sample)
            if n:
                warnings.append(f"{page}: still contains the sample text '{sample}' ({n} times): replace it with yours")
    for img in list(root.rglob("*.png")) + list(root.rglob("*.jpg")) + list(root.rglob("*.gif")):
        if img.stat().st_size > BIG_IMAGE:
            warnings.append(f"{img.relative_to(root).as_posix()} is {img.stat().st_size // 1000} KB: shrink it below 500 KB")
    if not (root / ".nojekyll").exists():
        warnings.append(".nojekyll is missing: add an empty file with this name so Pages publishes files as they are")
    print(f"checked {len(seen)} page(s) in {root.name}/")
    for w in warnings:
        print("WARNING:", w)
    for e in errors:
        print("ERROR:  ", e)
    print("OK: no broken links or images" if not errors else f"{len(errors)} error(s): fix them before you push")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
