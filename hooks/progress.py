"""Progress tracking for the notes (an MkDocs hook; see `hooks:` in mkdocs.yml).

Every syllabus page declares its writing status in its front matter:

    ---
    status: planned    # planned | draft | done
    ---

On every build this hook
  1. reads the status of every page, in navigation order;
  2. adds a one-line notice under the title of planned and draft pages; and
  3. replaces marker comments with generated Markdown. A marker is an HTML comment on a line
     of its own containing `progress:summary`, `progress:table`, or `progress:here`:
       summary  progress bar, counts, and a "next up" link (home and progress pages)
       table    every page grouped by part, with status icons (progress page)
       here     the pages below the current part or chapter (part and chapter landing pages)

You never need to edit this file to write notes: change `status:` in a page and rebuild.
"""
from __future__ import annotations

import posixpath
import re

from mkdocs.structure.pages import Page
from mkdocs.utils.meta import get_data

ICON = {
    "planned": ':material-circle-outline:{ .status-icon .status-icon--planned title="Planned" }',
    "draft": ':material-progress-pencil:{ .status-icon .status-icon--draft title="Draft" }',
    "done": ':material-check-circle:{ .status-icon .status-icon--done title="Complete" }',
}
NOTICE = {
    "planned": "**Planned page.** The learning goals and readings below are set; the explanation is still being written.",
    "draft": "**Draft.** Notes in progress, so expect gaps and rough edges.",
}
PROGRESS_PAGE = "00-start-here/progress.md"
MARKER = re.compile(r"^<!-- progress:(summary|table|here) -->[ \t]*$", re.MULTILINE)

_nav_pages: list[Page] = []  # every page in the navigation, in order
_pages: list[Page] = []      # only pages that declare a status
_status: dict[str, str] = {}
_desc: dict[str, str] = {}


def _front_matter(page: Page) -> dict:
    try:
        with open(page.file.abs_src_path, encoding="utf-8-sig") as fh:
            return get_data(fh.read())[1]
    except (OSError, TypeError):
        return {}


def _rel(target_uri: str, from_uri: str) -> str:
    return posixpath.relpath(target_uri, posixpath.dirname(from_uri) or ".")


def _label(page: Page) -> str:
    if posixpath.basename(page.file.src_uri) == "index.md" and page.parent is not None:
        return page.parent.title
    return page.title or page.file.src_uri


def _counts(pages: list[Page]) -> dict[str, int]:
    counts = {key: 0 for key in ICON}
    for page in pages:
        counts[_status[page.file.src_uri]] += 1
    return counts


def _next_up() -> Page | None:
    """The first unfinished page in reading order."""
    for page in _pages:
        if _status[page.file.src_uri] != "done":
            return page
    return None


def _summary(from_uri: str) -> str:
    total = len(_pages)
    if not total:
        return ""
    c = _counts(_pages)
    done, draft = 100 * c["done"] / total, 100 * c["draft"] / total
    bar = (f'<div class="bb-progress" role="img" aria-label="{c["done"]} of {total} pages complete, '
           f'{c["draft"]} in draft"><span class="bb-progress__done" style="width:{done:.2f}%"></span>'
           f'<span class="bb-progress__draft" style="width:{draft:.2f}%"></span></div>')
    legend = (f'{ICON["done"]} **{c["done"]}** complete · {ICON["draft"]} **{c["draft"]}** in draft · '
              f'{ICON["planned"]} **{c["planned"]}** planned · **{round(done)}%** of {total} pages done')
    lines = [bar, "", legend]
    nxt = _next_up()
    if nxt is not None:
        verb = "Continue" if _status[nxt.file.src_uri] == "draft" else "Next up"
        lines += ["", f"**{verb}:** [{_label(nxt)}]({_rel(nxt.file.src_uri, from_uri)})"]
        if from_uri != PROGRESS_PAGE:
            lines[-1] += f" · [all pages]({_rel(PROGRESS_PAGE, from_uri)})"
    return "\n".join(lines)


def _depth(uri: str, base: str = "") -> int:
    parts = uri[len(base) + 1:].split("/") if base else uri.split("/")[1:]
    depth = len(parts) - 1
    if parts[-1] == "index.md":
        depth -= 1
    return max(depth, 0)


def _part_title(folder: str) -> str:
    for page in _nav_pages:
        if page.file.src_uri == f"{folder}/index.md" and page.parent is not None:
            return page.parent.title
    return folder


def _table(from_uri: str) -> str:
    groups: dict[str, list[Page]] = {}
    for page in _pages:
        groups.setdefault(page.file.src_uri.split("/")[0], []).append(page)
    nxt = _next_up()
    out = []
    for folder, pages in groups.items():
        c = _counts(pages)
        opener = "???+" if nxt in pages else "???"
        out += [f'{opener} note bb-status-list "{_part_title(folder)} · {c["done"]} of {len(pages)} complete"', ""]
        for page in pages:
            indent = "    " * (1 + _depth(page.file.src_uri))
            out.append(f"{indent}- {ICON[_status[page.file.src_uri]]} [{_label(page)}]({_rel(page.file.src_uri, from_uri)})")
        out.append("")
    return "\n".join(out)


def _here(current: Page) -> str:
    base = posixpath.dirname(current.file.src_uri)
    out = []
    for page in _pages:
        uri = page.file.src_uri
        if page is current or not uri.startswith(base + "/"):
            continue
        indent = "    " * _depth(uri, base)
        desc = _desc.get(uri, "")
        tail = f'<br><span class="bb-desc">{desc}</span>' if desc else ""
        out.append(f"{indent}- {ICON[_status[uri]]} [{_label(page)}]({_rel(uri, current.file.src_uri)}){tail}")
    if not out:
        return ""
    return "\n".join(['<div class="bb-status-list" markdown>', ""] + out + ["", "</div>"])


def _insert_after_title(markdown: str, block: str) -> str:
    lines = markdown.split("\n")
    for i, line in enumerate(lines):
        if line.startswith("# "):
            return "\n".join(lines[: i + 1] + ["", block] + lines[i + 1:])
    return block + "\n\n" + markdown


def on_nav(nav, config, files):
    _nav_pages[:] = list(nav.pages)
    _pages.clear()
    _status.clear()
    _desc.clear()
    for page in _nav_pages:
        meta = _front_matter(page)
        status = meta.get("status")
        if status in ICON:
            _pages.append(page)
            _status[page.file.src_uri] = status
            _desc[page.file.src_uri] = str(meta.get("description", "")).strip()
    return nav


def on_page_markdown(markdown, page, config, files):
    uri = page.file.src_uri
    status = _status.get(uri)
    if status in NOTICE:
        notice = (f"{ICON[status]} {NOTICE[status]} [See progress]({_rel(PROGRESS_PAGE, uri)})\n"
                  f"{{ .bb-status-note .bb-status-note--{status} }}")
        markdown = _insert_after_title(markdown, notice)

    def replace(match: re.Match) -> str:
        kind = match.group(1)
        if kind == "summary":
            return _summary(uri)
        if kind == "table":
            return _table(uri)
        return _here(page)

    return MARKER.sub(replace, markdown)
