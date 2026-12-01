"""Publishing rules and progress tracking for the notes (an MkDocs hook; see `hooks:` in mkdocs.yml).

What is published (`mkdocs build`, which the GitHub Actions deploy runs):
  * pages with `status: done` in their front matter;
  * pages without a status (home page, course plan, reference lists), except
      - anything under docs/author/ (progress, study log, syllabus, roadmap, style guide), and
      - landing pages (an index.md without a status) that have nothing published below them.
Pages with `status: planned` or `status: draft` are drafts: MkDocs leaves them out of the built site, and this hook
removes them from the navigation, from the previous/next links, and from every link that points at them (the link
text stays, in grey). Readers never reach an unfinished page or a dead link.

Author view: `mkdocs serve` (or `BB_PREVIEW=1 mkdocs build`) shows every page, with a status notice at the top,
the `!!! plan` boxes, and the progress views. Plan boxes are author notes and are removed from the published site.

Markers (an HTML comment on a line of its own) that this hook replaces with generated Markdown:
  progress:lessons  the Start-here lessons (home page), each with its `needs:` and `time:` front matter if set
  progress:plan     every part and chapter; unpublished titles in grey (course plan)
  progress:here     the pages below the current part or chapter (landing pages)
  progress:summary  progress bar and next page (author progress page)
  progress:table    every page grouped by part, with status icons (author progress page)

Figures with a caption on lesson and chapter pages are numbered after the page's number (Figure 2.1, 2.2, …).

To publish a page you only change its front matter to `status: done`; nothing in this file needs editing.
"""
from __future__ import annotations

import logging
import os
import posixpath
import re

from mkdocs.structure.files import InclusionLevel
from mkdocs.structure.nav import Section
from mkdocs.structure.pages import Page
from mkdocs.structure.toc import TableOfContents
from mkdocs.utils.meta import get_data

STATUSES = ("planned", "draft", "done")
AUTHOR_DIR = "author/"
START_DIR = "00-start-here/"
PROGRESS_PAGE = "author/progress.md"
PLAN_GROUPS = ("Start here", "Core course", "Advanced topics")

ICON = {
    "planned": ':material-circle-outline:{ .status-icon .status-icon--planned title="Planned" }',
    "draft": ':material-progress-pencil:{ .status-icon .status-icon--draft title="Draft" }',
    "done": ':material-check-circle:{ .status-icon .status-icon--done title="Published" }',
    "author": ':material-lock-outline:{ .status-icon .status-icon--planned title="Author page" }',
}
NOTICE = {
    "planned": "**Planned** · not published. The plan box lists what this page will cover.",
    "draft": "**Draft** · not published until you set `status: done`.",
    "author": "**Author page** · visible in `mkdocs serve`, never published.",
    "landing": "**Not published yet** · this landing page appears once a page below it is done.",
}

MARKER = re.compile(r"^<!-- progress:(lessons|plan|here|summary|table) -->[ \t]*$", re.MULTILINE)
PLAN_BLOCK = re.compile(r"^(?:!!!|\?\?\?\+?)[ \t]+plan\b[^\n]*(?:\n|\Z)(?:[ \t]*\n|(?: {4}|\t)[^\n]*(?:\n|\Z))*", re.MULTILINE)
TEMPLATE_COMMENT = re.compile(r"<!--\s*WRITING TEMPLATE.*?-->", re.DOTALL)
MD_LINK = re.compile(r"(?<!!)\[([^\]\n]+)\]\(([^)\s#]+\.md)(#[^)\s]*)?\)")
FIGURE = re.compile(r"<figure\b([^>]*)>(.*?)</figure>", re.DOTALL)
CHAPTER_NUMBER = re.compile(r"^(?:Lesson\s+)?(\d+(?:\.\d+)*)\.?\s")  # "Lesson 2 · …", "1. …", "5.2 …"

_author_view = False
_meta: dict[str, dict] = {}       # src_uri -> front matter, for every documentation page
_status: dict[str, str] = {}      # src_uri -> status, for pages that declare one
_published: set[str] = set()      # src_uris that appear on the published site
_order: list[Page] = []           # every page in navigation order, before pruning
_tree: list = []                  # the full navigation, before pruning


# ----------------------------------------------------------------------------- helpers
def _rel(target_uri: str, from_uri: str) -> str:
    return posixpath.relpath(target_uri, posixpath.dirname(from_uri) or ".")


def _label(page: Page) -> str:
    if posixpath.basename(page.file.src_uri) == "index.md" and page.parent is not None:
        return page.parent.title
    return page.title or page.file.src_uri


def _desc(uri: str) -> str:
    return str(_meta.get(uri, {}).get("description", "")).strip()


def _item(page: Page, from_uri: str, with_desc: bool = False) -> str:
    """One list entry: a link if the page is visible, grey text otherwise."""
    uri = page.file.src_uri
    label = _label(page)
    visible = _author_view or uri in _published
    text = f"[{label}]({_rel(uri, from_uri)})" if visible else f'<span class="bb-soon">{label}</span>'
    if _author_view:
        text = f"{ICON.get(_status.get(uri), ICON['author'])} {text}"
    desc = _desc(uri) if with_desc else ""
    return text + (f' — <span class="bb-desc">{desc}</span>' if desc else "")


def _insert_after_title(markdown: str, block: str) -> str:
    lines = markdown.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[: i + 1] + ["", block] + lines[i + 1:])
    return block + "\n\n" + markdown


def _snapshot(items) -> list:
    out = []
    for item in items:
        if isinstance(item, Page):
            out.append(("page", item))
        elif isinstance(item, Section):
            out.append(("section", item.title, _snapshot(item.children)))
    return out


# ----------------------------------------------------------------------------- marker renderers
def _lessons(from_uri: str) -> str:
    lessons = [p for p in _order if p.file.src_uri.startswith(START_DIR) and p.file.src_uri in _status]
    lines = []
    for page in lessons:
        uri = page.file.src_uri
        if not (_author_view or uri in _published):
            continue
        icon = f"{ICON[_status[uri]]} " if _author_view else ""
        title = re.sub(r"^Lesson \d+ · ", "", _label(page))
        # Optional front matter: what the lesson needs and how long it takes, e.g. "Python and Pillow · 15 min".
        info = " · ".join(str(_meta[uri][key]).strip() for key in ("needs", "time") if _meta.get(uri, {}).get(key))
        entry = f"1. {icon}**[{title}]({_rel(uri, from_uri)})**  \n   <span class=\"bb-desc\">{_desc(uri)}</span>"
        lines.append(entry + (f'  \n   <span class="bb-meta">{info}</span>' if info else ""))
    return "\n".join(['<div class="bb-lessons" markdown>', ""] + lines + ["", "</div>"]) if lines else ""


def _plan(from_uri: str) -> str:
    def entries(nodes, depth):
        lines = []
        for node in nodes:
            if node[0] == "page":
                page = node[1]
                if page.file.src_uri == from_uri:
                    continue
                lines.append("    " * depth + "- " + _item(page, from_uri))
            else:
                children = node[2]
                head = children[0] if children and children[0][0] == "page" else None
                if head and posixpath.basename(head[1].file.src_uri) == "index.md":
                    lines.append("    " * depth + "- " + _item(head[1], from_uri))
                    lines += entries(children[1:], depth + 1)
                else:
                    lines.append("    " * depth + f"- {node[1]}")
                    lines += entries(children, depth + 1)
        return lines

    upcoming = [p for p in _order
                if p.file.src_uri in _status and p.file.src_uri not in _published
                and not p.file.src_uri.startswith(("appendix/", AUTHOR_DIR))][:3]
    # Both lists name unpublished pages; keep them out of search so searches land on real lessons.
    out = []
    if upcoming:
        out += ["## Coming up", "", '<div class="bb-outline" data-search-exclude="true" markdown>', ""]
        out += ["- " + _item(p, from_uri) for p in upcoming] + ["", "</div>", ""]
    out += ["## Full outline", "", '<div class="bb-outline" data-search-exclude="true" markdown>', ""]
    for node in _tree:
        if node[0] != "section" or node[1] not in PLAN_GROUPS:
            continue
        out += [f"### {node[1]}", ""]
        if node[1] == "Start here":
            out += [line for line in entries(node[2], 0)] + [""]
            continue
        for part in node[2]:
            if part[0] != "section":
                continue
            children = part[2]
            index = children[0][1] if children and children[0][0] == "page" else None
            out += [f'??? abstract "{part[1]}"', ""]
            if index is not None and _desc(index.file.src_uri):
                out += [f"    *{_desc(index.file.src_uri)}*", ""]
            if index is not None and (_author_view or index.file.src_uri in _published):
                out += [f"    [Open this part]({_rel(index.file.src_uri, from_uri)})", ""]
            out += ["    " + line for line in entries(children[1:] if index is not None else children, 0)] + [""]
    out += ["</div>", ""]
    return "\n".join(out)


def _here(current: Page) -> str:
    base = posixpath.dirname(current.file.src_uri)
    lines = []
    for page in _order:
        uri = page.file.src_uri
        if page is current or not uri.startswith(base + "/") or uri not in _status:
            continue
        if not (_author_view or uri in _published):
            continue
        rest = uri[len(base) + 1:].split("/")
        depth = (len(rest) - 1 - (rest[-1] == "index.md")) if _author_view else 0
        lines.append("    " * max(depth, 0) + "- " + _item(page, current.file.src_uri, with_desc=True))
    if not lines:
        return "*The pages of this section are on the way.*"
    return "\n".join(['<div class="bb-status-list" markdown>', ""] + lines + ["", "</div>"])


def _counts(pages: list[Page]) -> dict[str, int]:
    counts = {key: 0 for key in STATUSES}
    for page in pages:
        counts[_status[page.file.src_uri]] += 1
    return counts


def _summary(from_uri: str) -> str:
    pages = [p for p in _order if p.file.src_uri in _status]
    if not pages:
        return ""
    total, c = len(pages), _counts(pages)
    done, draft = 100 * c["done"] / total, 100 * c["draft"] / total
    bar = (f'<div class="bb-progress" role="img" aria-label="{c["done"]} of {total} pages published, {c["draft"]} in draft">'
           f'<span class="bb-progress__done" style="width:{done:.2f}%"></span>'
           f'<span class="bb-progress__draft" style="width:{draft:.2f}%"></span></div>')
    legend = (f'{ICON["done"]} **{c["done"]}** published · {ICON["draft"]} **{c["draft"]}** in draft · '
              f'{ICON["planned"]} **{c["planned"]}** planned · **{round(done)}%** of {total} pages')
    lines = [bar, "", legend]
    nxt = next((p for p in pages if _status[p.file.src_uri] != "done"), None)
    if nxt is not None:
        verb = "Continue" if _status[nxt.file.src_uri] == "draft" else "Next up"
        lines += ["", f"**{verb}:** [{_label(nxt)}]({_rel(nxt.file.src_uri, from_uri)})"]
    return "\n".join(lines)


def _table(from_uri: str) -> str:
    groups: dict[str, list[Page]] = {}
    for page in _order:
        if page.file.src_uri in _status:
            groups.setdefault(page.file.src_uri.split("/")[0], []).append(page)
    nxt = next((p for p in _order if _status.get(p.file.src_uri) in ("planned", "draft")), None)
    out = []
    for folder, pages in groups.items():
        title = next((_label(p) for p in _order if p.file.src_uri == f"{folder}/index.md"), None)
        title = title or (pages[0].parent.title if pages[0].parent else folder)
        c = _counts(pages)
        opener = "???+" if nxt in pages else "???"
        out += [f'{opener} note bb-status-list "{title} · {c["done"]} of {len(pages)} published"', ""]
        for page in pages:
            rest = page.file.src_uri.split("/")[1:]
            depth = max(len(rest) - 1 - (rest[-1] == "index.md"), 0)
            out.append("    " * (1 + depth) + "- " + _item(page, from_uri))
        out.append("")
    return "\n".join(out)


# ----------------------------------------------------------------------------- MkDocs events
def on_startup(command, dirty):
    global _author_view
    _author_view = command == "serve" or os.environ.get("BB_PREVIEW") == "1"
    if not _author_view:
        # MkDocs logs every navigation entry that points at a draft; on the published build that is expected.
        logging.getLogger("mkdocs.structure.nav").addFilter(
            lambda record: "excluded from the built site" not in record.getMessage())


def on_files(files, config):
    _meta.clear()
    _status.clear()
    _published.clear()
    pages = list(files.documentation_pages())
    for file in pages:
        try:
            with open(file.abs_src_path, encoding="utf-8-sig") as fh:
                meta = get_data(fh.read())[1]
        except (OSError, TypeError):
            meta = {}
        _meta[file.src_uri] = meta
        if meta.get("status") in STATUSES:
            _status[file.src_uri] = meta["status"]

    for file in pages:  # pages that decide for themselves
        uri = file.src_uri
        if uri.startswith(AUTHOR_DIR):
            continue
        if uri in _status:
            if _status[uri] == "done":
                _published.add(uri)
        elif posixpath.basename(uri) != "index.md" or uri == "index.md":
            _published.add(uri)
    for file in pages:  # landing pages follow the pages below them
        uri = file.src_uri
        if uri in _status or uri.startswith(AUTHOR_DIR) or posixpath.basename(uri) != "index.md" or uri == "index.md":
            continue
        base = posixpath.dirname(uri) + "/"
        if any(other.startswith(base) and other != uri for other in _published):
            _published.add(uri)

    if not _author_view:
        for file in pages:
            if file.src_uri not in _published:
                file.inclusion = InclusionLevel.DRAFT
    return files


def on_nav(nav, config, files):
    _order[:] = list(nav.pages)
    _tree[:] = _snapshot(nav.items)
    if _author_view:
        return nav

    def prune(items):
        kept = []
        for item in items:
            if isinstance(item, Page):
                if item.file.src_uri in _published:
                    kept.append(item)
            elif isinstance(item, Section):
                item.children = prune(item.children)
                if item.children:
                    kept.append(item)
            else:
                kept.append(item)
        return kept

    nav.items = prune(nav.items)
    pages = [p for p in nav.pages if p.file.src_uri in _published]
    nav.pages = pages
    for i, page in enumerate(pages):
        page.previous_page = pages[i - 1] if i else None
        page.next_page = pages[i + 1] if i + 1 < len(pages) else None
    return nav


def on_page_markdown(markdown, page, config, files):
    uri = page.file.src_uri
    if _author_view:
        if uri not in _published:
            kind = _status.get(uri) or ("author" if uri.startswith(AUTHOR_DIR) else "landing")
            icon = ICON.get(kind, ICON["author"])
            link = "" if kind == "author" else f" [Progress]({_rel(PROGRESS_PAGE, uri)})"
            note = f"{icon} {NOTICE[kind]}{link}\n{{ .bb-status-note .bb-status-note--{kind} }}"
            markdown = _insert_after_title(markdown, note)
    else:
        markdown = PLAN_BLOCK.sub("", markdown)
        markdown = TEMPLATE_COMMENT.sub("", markdown)
        page.meta.pop("status", None)  # no status icons in the published navigation

    renderers = {"lessons": _lessons, "plan": _plan, "summary": _summary, "table": _table}

    def replace(match: re.Match) -> str:
        kind = match.group(1)
        return _here(page) if kind == "here" else renderers[kind](uri)

    markdown = MARKER.sub(replace, markdown)

    if not _author_view:
        base = posixpath.dirname(uri)

        def unlink(match: re.Match) -> str:
            label, target = match.group(1), match.group(2)
            if "://" in target:
                return match.group(0)
            resolved = posixpath.normpath(posixpath.join(base, target))
            if resolved in _meta and resolved not in _published:
                grey = f'<span class="bb-soon">{label}</span>'
                line = markdown[markdown.rfind("\n", 0, match.start()) + 1:match.start()]
                in_list_or_table = re.match(r"\s*([-*+]|\d+\.|:|\|)\s", line) is not None
                return grey if in_list_or_table else grey + ' <span class="bb-soon-note">(coming soon)</span>'
            return match.group(0)

        markdown = MD_LINK.sub(unlink, markdown)
    return markdown


def _number_figures(html: str, prefix: str) -> str:
    """Start every figure caption with "Figure <chapter>.<n>" and give the figure a matching id, e.g. figure-2-3."""
    count = 0

    def number(match: re.Match) -> str:
        nonlocal count
        attrs, body = match.group(1), match.group(2)
        caption = re.search(r"<figcaption\b[^>]*>", body)
        if caption is None:
            return match.group(0)
        count += 1
        at = caption.end()
        thumb = re.match(r"\s*<img\b[^>]*>\s*<span\b[^>]*>", body[at:])  # a caption that starts with a thumbnail
        if thumb:
            at += thumb.end()
        if not re.search(r"\sid=", attrs):
            attrs += f' id="figure-{prefix.replace(".", "-")}-{count}"'
        label = f'<span class="bb-fignum">Figure {prefix}.{count}.</span> '
        return f"<figure{attrs}>{body[:at]}{label}{body[at:]}</figure>"

    return FIGURE.sub(number, html)


def on_page_content(html, page, config, files):
    # With toc.integrate, Material shows the page contents in the navigation even when the page sets
    # `hide: [toc]`; honor the setting (used on the home page).
    if "toc" in (page.meta.get("hide") or []):
        page.toc = TableOfContents([])
    # Number the figures of lessons and chapters after the number in the page's title: "Lesson 2 · …" gives
    # Figure 2.1, 2.2, …; "5.2 Bicubic" gives Figure 5.2.1, …. Other pages keep plain captions.
    number = CHAPTER_NUMBER.match(_label(page))
    if number:
        html = _number_figures(html, number.group(1))
        # MkDocs checks links to anchors after every page is built, so register the new figure ids: a link such as
        # [Figure 2.3](#figure-2-3) then passes `mkdocs build --strict`.
        if page.present_anchor_ids is not None:
            page.present_anchor_ids.update(re.findall(r'<figure\b[^>]*\sid="(figure-[0-9-]+)"', html))
    return html
