#!/usr/bin/env python3
"""Check blog posts in _blog/ before they go into a pull request.

    python scripts/check_posts.py                  check every post
    python scripts/check_posts.py _blog/x.md       check one post

Errors (exit code 1) would break the page or break a rule in
content/STYLE_GUIDE.md. Warnings are worth a look but don't block.

Uses only the Python standard library (3.8+). It reads the subset of YAML the
post template uses: plain values, quoted values, lists, and lists of key/value
items. It does not run Jekyll; to see the real page, build the site.
"""

import datetime
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BLOG_DIR = ROOT / "_blog"
COMPETITORS_FILE = ROOT / "content" / "COMPETITORS.md"

REQUIRED = ["title", "description", "slug", "date", "updated", "keyword", "post_type", "competitors"]
POST_TYPES = {"comparison", "alternatives", "guide"}
SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")
KEY_RE = re.compile(r"^([A-Za-z_][\w-]*):(?:\s+(.*)|\s*)$")
WORD_RANGE = (1000, 1800)
DESCRIPTION_RANGE = (110, 160)
COMPETITOR_FACTS_MAX_AGE_DAYS = 30


class FrontMatterError(Exception):
    pass


def unquote(raw):
    """A YAML scalar from the subset we use: quoted, or plain with an optional # comment."""
    raw = raw.strip()
    if not raw:
        return ""
    if raw[0] in "\"'":
        quote = raw[0]
        end = 1
        while True:
            end = raw.find(quote, end)
            if end == -1:
                raise FrontMatterError("unclosed quote in: " + raw)
            if quote == "'" and raw[end + 1:end + 2] == "'":
                end += 2
                continue
            if quote == '"' and raw[end - 1] == "\\":
                end += 1
                continue
            break
        value = raw[1:end]
        return value.replace("''", "'") if quote == "'" else value.replace('\\"', '"')
    return re.split(r"\s+#", raw, maxsplit=1)[0].strip()


def flow_list(raw):
    raw = re.split(r"\]\s*#", raw, maxsplit=1)[0].strip()
    if not raw.endswith("]"):
        raw += "]"
    inner = raw[1:-1].strip()
    return [unquote(part) for part in inner.split(",")] if inner else []


def parse_front_matter(text):
    """Parse the front matter subset into a dict of strings, lists and lists of dicts."""
    data = {}
    key = None          # current top-level key
    item = None         # current dict inside a list of key/value items
    last = None         # (container, key) of the last scalar, for block and continued values
    block = None        # (container, key, indent, folded) while reading a | or > value

    for lineno, line in enumerate(text.splitlines(), 1):
        indent = len(line) - len(line.lstrip(" "))
        stripped = line.strip()

        if block:
            container, block_key, block_indent, folded = block
            if not stripped or indent > block_indent:
                joiner = " " if folded else "\n"
                container[block_key] = (container[block_key] + joiner + stripped).strip()
                continue
            block = None

        if not stripped or stripped.startswith("#"):
            continue
        if "\t" in line[:indent + 1]:
            raise FrontMatterError("line %d: use spaces, not tabs" % lineno)

        def set_value(container, name, raw, key_indent):
            nonlocal block, last
            raw = raw or ""
            if raw.strip() in ("|", "|-", ">", ">-"):
                container[name] = ""
                block = (container, name, key_indent, raw.strip().startswith(">"))
            elif raw.strip().startswith("["):
                container[name] = flow_list(raw.strip())
            else:
                container[name] = unquote(raw)
            last = (container, name)

        if indent == 0:
            match = KEY_RE.match(line)
            if not match:
                raise FrontMatterError("line %d: expected `key: value`" % lineno)
            key, raw = match.group(1), match.group(2)
            item = None
            if raw is None or raw.strip() == "" or raw.strip().startswith("#"):
                data[key] = []      # a list follows (or the value is empty)
                last = None
            else:
                set_value(data, key, raw, 0)
            continue

        if key is None:
            raise FrontMatterError("line %d: indented line before any key" % lineno)

        if stripped == "-" or stripped.startswith("- "):
            if not isinstance(data.get(key), list):
                raise FrontMatterError("line %d: list item under `%s`, which isn't a list" % (lineno, key))
            body = stripped[1:].strip()
            match = KEY_RE.match(body)
            if match:
                item = {}
                data[key].append(item)
                set_value(item, match.group(1), match.group(2), indent + 2)
            else:
                item = None
                data[key].append(unquote(body))
                last = None
            continue

        match = KEY_RE.match(stripped)
        if match and isinstance(item, dict):
            set_value(item, match.group(1), match.group(2), indent)
        elif last:
            container, name = last
            container[name] = (str(container[name]) + " " + stripped).strip()
        else:
            raise FrontMatterError("line %d: couldn't read this line" % lineno)

    return data


def split_post(text):
    match = re.match(r"\A---[ \t]*\r?\n(.*?)\r?\n---[ \t]*(?:\r?\n(.*))?\Z", text, re.S)
    if not match:
        return None, text
    return match.group(1), match.group(2) or ""


def parse_date(value):
    if not isinstance(value, str) or not DATE_RE.match(value):
        return None
    try:
        return datetime.date.fromisoformat(value)
    except ValueError:
        return None


def as_list(value):
    if isinstance(value, list):
        return value
    if value in ("", None):
        return []
    return [value]


def competitor_rows():
    """App name (lower case) -> its row in COMPETITORS.md, as {column heading: cell}."""
    rows = {}
    if not COMPETITORS_FILE.exists():
        return rows
    headings = None
    for line in COMPETITORS_FILE.read_text(encoding="utf-8-sig").splitlines():
        if not line.startswith("|"):
            headings = None if not line.strip() else headings
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if headings is None:
            headings = [cell.lower() for cell in cells]
            continue
        if set(line.replace("|", "").strip()) <= set("-: "):
            continue
        row = dict(zip(headings, cells))
        name = row.get("app", "").strip("_* ").lower()
        if name and not name.startswith("("):
            rows[name] = row
    return rows


def body_words(body):
    text = re.sub(r"\{%\s*comment\s*%\}.*?\{%\s*endcomment\s*%\}", " ", body, flags=re.S)
    text = re.sub(r"\{%.*?%\}|\{\{.*?\}\}", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\]\([^)]*\)", "]", text)
    return re.findall(r"[A-Za-z0-9][A-Za-z0-9'’.\-]*", text)


def check_post(path, all_slugs, competitors, today):
    errors, warnings = [], []
    text = path.read_text(encoding="utf-8-sig")
    front, body = split_post(text)
    if front is None:
        return ["no front matter: the file must start with a line of three dashes"], warnings
    try:
        data = parse_front_matter(front)
    except FrontMatterError as exc:
        return ["front matter: %s" % exc], warnings

    for field in REQUIRED:
        if field not in data:
            errors.append("missing `%s`" % field)
        elif field != "competitors" and data[field] in ("", [], None):
            errors.append("`%s` is empty" % field)
    if "published" in data:
        errors.append("remove `published:`; Jekyll uses that name to hide posts. The publish date goes in `date`.")
    if "TODO" in front or "TODO" in body:
        errors.append("there's still a TODO in the post")

    slug = data.get("slug", "")
    if isinstance(slug, str) and slug and "TODO" not in slug:
        if not SLUG_RE.match(slug):
            errors.append("slug `%s` must be lower-case words joined by hyphens" % slug)
        if slug != path.stem:
            errors.append("slug `%s` doesn't match the file name `%s`" % (slug, path.name))

    published = parse_date(data.get("date"))
    updated = parse_date(data.get("updated"))
    if data.get("date") and not published:
        errors.append("`date` must be a real date written as YYYY-MM-DD")
    if data.get("updated") and not updated:
        errors.append("`updated` must be a real date written as YYYY-MM-DD")
    if published and updated and updated < published:
        errors.append("`updated` is earlier than `date`")
    if published and published > today:
        warnings.append("`date` is in the future, so the post stays hidden from the blog index and sitemap until then")

    post_type = data.get("post_type")
    if post_type and "TODO" not in str(post_type) and post_type not in POST_TYPES:
        errors.append("`post_type` must be one of: %s" % ", ".join(sorted(POST_TYPES)))

    title = str(data.get("title", ""))
    seo_title = str(data.get("seo_title", ""))
    if len(title) > 70 and not seo_title:
        warnings.append("title is %d characters; add a shorter `seo_title` (under ~60)" % len(title))
    if len(seo_title) > 65:
        warnings.append("seo_title is %d characters; aim for under ~60" % len(seo_title))
    description = str(data.get("description", ""))
    if description and not DESCRIPTION_RANGE[0] <= len(description) <= DESCRIPTION_RANGE[1]:
        warnings.append("description is %d characters; aim for 120-155" % len(description))

    keyword = str(data.get("keyword", ""))
    words = body_words(body)
    if keyword and "TODO" not in keyword:
        keyword = keyword.lower()
        opening = " ".join(words[:120]).lower()
        if keyword not in title.lower() and keyword not in seo_title.lower():
            warnings.append("the target keyword isn't in the title")
        if keyword not in description.lower():
            warnings.append("the target keyword isn't in the description")
        if keyword not in opening:
            warnings.append("the target keyword isn't in the first 100 or so words")
    if not WORD_RANGE[0] <= len(words) <= WORD_RANGE[1]:
        warnings.append("body is about %d words; aim for %d-%d" % (len(words), WORD_RANGE[0], WORD_RANGE[1]))

    # Competitors: each needs a verified, recent row in COMPETITORS.md and the post needs sources.
    names = [str(name) for name in as_list(data.get("competitors"))]
    for name in names:
        if "TODO" in name:
            continue
        row = competitors.get(name.lower())
        if not row:
            errors.append("competitor `%s` has no row in content/COMPETITORS.md" % name)
            continue
        verified = parse_date(row.get("date verified", ""))
        if not verified:
            errors.append("competitor `%s` has no `Date verified` in content/COMPETITORS.md" % name)
        elif (today - verified).days > COMPETITOR_FACTS_MAX_AGE_DAYS:
            warnings.append("competitor `%s` was last verified %s; re-check it" % (name, verified))
    sources = as_list(data.get("sources"))
    if names and not sources:
        errors.append("the post names other apps but has no `sources`")
    for index, source in enumerate(sources, 1):
        if not isinstance(source, dict):
            errors.append("sources item %d needs title, url and checked" % index)
            continue
        if not source.get("title"):
            errors.append("sources item %d has no title" % index)
        if not re.match(r"^https?://", str(source.get("url", ""))):
            errors.append("sources item %d needs a full URL" % index)
        checked = parse_date(source.get("checked"))
        if not checked:
            errors.append("sources item %d needs `checked: YYYY-MM-DD`" % index)
        elif published and checked > (updated or published):
            warnings.append("sources item %d was checked after the post's `updated` date" % index)

    for related in as_list(data.get("related")):
        related = str(related)
        if "TODO" in related:
            continue
        if not SLUG_RE.match(related):
            errors.append("related `%s` isn't a slug" % related)
        elif related == slug:
            errors.append("the post lists itself in `related`")
        elif related not in all_slugs:
            warnings.append("related `%s` isn't in _blog/ yet; it's skipped until that post exists" % related)

    for field, needed in (("faq", ("q", "a")), ("list_items", ("name", "url"))):
        for index, entry in enumerate(as_list(data.get(field)), 1):
            if not isinstance(entry, dict) or any(not entry.get(part) for part in needed):
                errors.append("%s item %d needs %s" % (field, index, " and ".join(needed)))
    if post_type == "alternatives" and not as_list(data.get("list_items")):
        warnings.append("alternatives posts should have `list_items` for the ItemList structured data")

    # Body structure.
    for lineno, line in enumerate(body.splitlines(), 1):
        if re.match(r"^#\s", line):
            errors.append("body line %d is an H1; the layout adds the H1, so start at ##" % lineno)
        if re.match(r"^#{2,3}\s+(faq|frequently asked)", line, re.I):
            warnings.append("body line %d: put FAQs in the `faq` front matter so the FAQ schema matches" % lineno)
    for link in re.findall(r"(?:\]\(|href=\")(?:https://habitcrew\.co)?/blog/([a-z0-9-]+)/?[\")#]", body):
        if link not in all_slugs:
            errors.append("links to /blog/%s/, which doesn't exist in _blog/" % link)
    if re.search(r"\{%\s*comment\s*%\}", body):
        warnings.append("template comment blocks are still in the body; delete them")
    if body.count("{%") != body.count("%}") or body.count("{{") != body.count("}}"):
        errors.append("unbalanced Liquid braces in the body")
    for tag in re.findall(r"\{%-?\s*(\w+)", body):
        if tag not in ("include", "comment", "endcomment", "raw", "endraw"):
            warnings.append("unexpected Liquid tag `%s` in the body" % tag)
    if len(re.findall(r"include\s+app-cta\.html", body)) > 1:
        errors.append("more than one mid-post download block (app-cta.html)")
    disclosures = len(re.findall(r"include\s+disclosure\.html", body))
    if disclosures > 1:
        errors.append("the disclosure note (disclosure.html) is included more than once")
    elif disclosures == 0 and post_type in ("comparison", "alternatives"):
        warnings.append("put {% include disclosure.html %} just above the HabitCrew section")

    return errors, warnings


def main(argv):
    today = datetime.date.today()
    all_posts = sorted(BLOG_DIR.glob("*.md")) if BLOG_DIR.exists() else []
    all_slugs = {path.stem for path in all_posts}
    targets = [Path(arg).resolve() for arg in argv] or all_posts
    if not targets:
        print("No posts in _blog/ yet.")
        return 0

    competitors = competitor_rows()
    total_errors = total_warnings = 0
    for path in targets:
        if not path.exists():
            print("ERROR    %s: file not found" % path)
            total_errors += 1
            continue
        errors, warnings = check_post(path, all_slugs, competitors, today)
        name = path.relative_to(ROOT) if ROOT in path.parents else path
        for message in errors:
            print("ERROR    %s: %s" % (name, message))
        for message in warnings:
            print("warning  %s: %s" % (name, message))
        if not errors and not warnings:
            print("ok       %s" % name)
        total_errors += len(errors)
        total_warnings += len(warnings)

    print("\n%d post(s) checked: %d error(s), %d warning(s)." % (len(targets), total_errors, total_warnings))
    return 1 if total_errors else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
