#!/usr/bin/env python3
"""Cache selected IEEE 802.3 AI-relevant project public materials."""

from __future__ import annotations

import hashlib
import html.parser
import json
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


ROOT = Path(__file__).resolve().parents[1]
CACHE_DIR = ROOT / "ieee802_3_ai_related_cache"
METADATA_DIR = ROOT / "ieee802_3_ai_related_metadata"
CHECKLIST = ROOT / "IEEE-802p3-ai-related-cache-checklist.md"
PROJECTS_JSON = METADATA_DIR / "projects.json"
DOCUMENTS_JSON = METADATA_DIR / "documents.json"
REQUEST_DELAY_SECONDS = 0.75

DOWNLOAD_EXTENSIONS = {
    ".pdf",
    ".ppt",
    ".pptx",
    ".xls",
    ".xlsx",
    ".doc",
    ".docx",
    ".zip",
    ".s4p",
    ".s8p",
    ".s12p",
    ".s16p",
    ".s32p",
    ".mat",
    ".csv",
    ".txt",
}

PROJECTS = [
    {
        "slug": "200GMMF",
        "title": "IEEE 802.3 200 Gb/s per Wavelength MMF PHYs Study Group",
        "home_url": "https://www.ieee802.org/3/200GMMF/index.html",
        "public_url": "https://www.ieee802.org/3/200GMMF/public/index.html",
        "status": "predecessor study group; transitioned to P802.3ds after PAR approval",
        "relevance": "200 Gb/s per wavelength VCSEL/MMF short-reach optics for AI cluster scale-out inside the rack/row.",
    },
    {
        "slug": "ds",
        "title": "IEEE P802.3ds 200 Gb/s per Wavelength MMF PHYs Task Force",
        "home_url": "https://www.ieee802.org/3/ds/index.html",
        "public_url": "https://www.ieee802.org/3/ds/public/index.html",
        "status": "active task force",
        "relevance": "Current 200 Gb/s per wavelength MMF PHY project; directly relevant to high-radix, short-reach AI scale-out links.",
    },
    {
        "slug": "400GPL",
        "title": "IEEE 802.3 400 Gb/s/Lane Signaling Study Group",
        "home_url": "https://www.ieee802.org/3/400GPL/index.html",
        "public_url": "https://www.ieee802.org/3/400GPL/public/index.html",
        "status": "active study group",
        "relevance": "Post-E4AI 400 Gb/s per lane electrical and <=500 m SMF signaling path; key next step for AI-driven 3.2T-class Ethernet.",
    },
]

KNOWN_REPLACEMENTS = {
    "https://www.ieee802.org/3/200GMMF/public/Plenary_Nov_11-2025/approved_meeting_minutes_200gmmf_01_2511.pdf": (
        "https://www.ieee802.org/3/200GMMF/public/Plenary_Nov_11-2025/unapproved_meeting_minutes_200gmmf_01_2511.pdf",
        "Source page link returns 404; adjacent unapproved-meeting-minutes file exists.",
    ),
}


class LinkParser(html.parser.HTMLParser):
    def __init__(self, parent_url: str) -> None:
        super().__init__(convert_charrefs=True)
        self.parent_url = parent_url
        self.links: list[dict[str, str]] = []
        self._href: str | None = None
        self._text: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        if tag.lower() != "a":
            return
        href = dict(attrs).get("href")
        if not href:
            return
        self._href = urllib.parse.urljoin(self.parent_url, href)
        self._text = []

    def handle_data(self, data: str) -> None:
        if self._href is not None:
            self._text.append(data)

    def handle_endtag(self, tag: str) -> None:
        if tag.lower() != "a" or self._href is None:
            return
        self.links.append({"href": self._href, "text": clean_inline("".join(self._text))})
        self._href = None
        self._text = []


@dataclass(frozen=True)
class Page:
    project_slug: str
    project_title: str
    slug: str
    title: str
    url: str
    kind: str
    path: str


@dataclass(frozen=True)
class Download:
    project_slug: str
    project_title: str
    page_slug: str
    page_title: str
    page_kind: str
    title: str
    url: str
    source_parent_url: str
    path: str
    status: str
    size: int
    sha256: str
    note: str = ""


def clean_inline(value: str) -> str:
    value = value.replace("\xa0", " ")
    value = re.sub(r"\s+", " ", value).strip()
    return value


def fetch(url: str, *, attempts: int = 3) -> bytes:
    headers = {"User-Agent": "Mozilla/5.0 (compatible; local IEEE 802.3 AI-related cache)"}
    request = urllib.request.Request(url, headers=headers)
    last_error: Exception | None = None
    for attempt in range(1, attempts + 1):
        try:
            with urllib.request.urlopen(request, timeout=60) as response:
                return response.read()
        except (urllib.error.URLError, TimeoutError) as exc:
            last_error = exc
            if attempt != attempts:
                time.sleep(1.5 * attempt)
    raise RuntimeError(f"failed to fetch {url}: {last_error}")


def polite_pause() -> None:
    time.sleep(REQUEST_DELAY_SECONDS)


def decode_html(data: bytes) -> str:
    for encoding in ("utf-8", "windows-1252", "latin-1"):
        try:
            return data.decode(encoding)
        except UnicodeDecodeError:
            continue
    return data.decode("utf-8", errors="replace")


def parse_links(html: bytes, parent_url: str) -> list[dict[str, str]]:
    parser = LinkParser(parent_url)
    parser.feed(decode_html(html))
    return parser.links


def is_download(url: str) -> bool:
    return Path(urllib.parse.urlparse(url).path).suffix.lower() in DOWNLOAD_EXTENSIONS


def file_name_for(url: str) -> str:
    parsed = urllib.parse.urlparse(url)
    name = Path(urllib.parse.unquote(parsed.path)).name
    return name or hashlib.sha256(url.encode()).hexdigest()[:16]


def page_slug_from_url(project_slug: str, url: str, *, fallback: str) -> str:
    parsed = urllib.parse.urlparse(url)
    path = parsed.path.rstrip("/")
    if path.endswith("/index.html"):
        path = path[: -len("/index.html")]
    name = Path(path).name
    return name or fallback or project_slug


def relative_page_dir(project_slug: str, page_slug: str) -> Path:
    return CACHE_DIR / project_slug / page_slug


def write_bytes_if_changed(path: Path, data: bytes) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    if path.exists() and path.read_bytes() == data:
        return
    path.write_bytes(data)


def cache_file(url: str, path: Path) -> tuple[str, int, str]:
    if path.exists() and path.stat().st_size > 0:
        data = path.read_bytes()
        return ("cached", len(data), hashlib.sha256(data).hexdigest())
    data = fetch(url)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    return ("downloaded", len(data), hashlib.sha256(data).hexdigest())


def discover_project(project: dict[str, str]) -> tuple[list[Page], list[Download]]:
    project_slug = project["slug"]
    pages: list[Page] = []
    downloads: list[Download] = []

    for kind, url, slug, title in (
        ("home", project["home_url"], "_home", f"{project['title']} home page"),
        ("public_index", project["public_url"], "public_index", f"{project['title']} public index"),
    ):
        html = fetch(url)
        polite_pause()
        path = relative_page_dir(project_slug, slug) / "index.html"
        write_bytes_if_changed(path, html)
        page = Page(
            project_slug=project_slug,
            project_title=project["title"],
            slug=slug,
            title=title,
            url=url,
            kind=kind,
            path=str(path.relative_to(ROOT)),
        )
        pages.append(page)
        downloads.extend(discover_downloads(page, html))

    public_html = (relative_page_dir(project_slug, "public_index") / "index.html").read_bytes()
    for link in parse_links(public_html, project["public_url"]):
        url = link["href"]
        parsed = urllib.parse.urlparse(url)
        public_path = urllib.parse.urlparse(project["public_url"]).path.rsplit("/", 1)[0] + "/"
        if parsed.netloc not in {"www.ieee802.org", "ieee802.org"}:
            continue
        if not parsed.path.startswith(public_path):
            continue
        if is_download(url):
            continue
        if url.rstrip("/").endswith("/public"):
            continue

        meeting_url = url if url.endswith("/") or url.endswith(".html") else f"{url}/index.html"
        meeting_slug = page_slug_from_url(project_slug, meeting_url, fallback=link["text"])
        try:
            html = fetch(meeting_url)
            polite_pause()
            path = relative_page_dir(project_slug, meeting_slug) / "index.html"
            write_bytes_if_changed(path, html)
            page = Page(
                project_slug=project_slug,
                project_title=project["title"],
                slug=meeting_slug,
                title=link["text"] or meeting_slug,
                url=meeting_url,
                kind="meeting",
                path=str(path.relative_to(ROOT)),
            )
            pages.append(page)
            downloads.extend(discover_downloads(page, html))
            print(f"{project_slug}: cached page {meeting_slug}", flush=True)
        except Exception as exc:
            print(f"{project_slug}: error fetching {meeting_url}: {exc}", file=sys.stderr, flush=True)

    return pages, downloads


def discover_downloads(page: Page, html: bytes) -> list[Download]:
    downloads: list[Download] = []
    seen: set[str] = set()
    for link in parse_links(html, page.url):
        url = link["href"]
        if not is_download(url) or url in seen:
            continue
        seen.add(url)
        cache_url, note = KNOWN_REPLACEMENTS.get(url, (url, ""))
        local_path = relative_page_dir(page.project_slug, page.slug) / file_name_for(cache_url)
        try:
            status, size, sha256 = cache_file(cache_url, local_path)
            if status == "downloaded":
                polite_pause()
        except Exception as exc:
            status, size, sha256 = (f"error: {exc}", 0, "")
        downloads.append(
            Download(
                project_slug=page.project_slug,
                project_title=page.project_title,
                page_slug=page.slug,
                page_title=page.title,
                page_kind=page.kind,
                title=link["text"] or file_name_for(url),
                url=cache_url,
                source_parent_url=page.url,
                path=str(local_path.relative_to(ROOT)),
                status=status,
                size=size,
                sha256=sha256,
                note=note,
            )
        )
        print(f"{page.project_slug}/{page.slug}: {status} {local_path.name}", flush=True)
    return downloads


def project_sort_key(page: Page) -> tuple[str, int, str]:
    kind_order = {"home": 0, "public_index": 1, "meeting": 2}
    return (page.project_slug, kind_order.get(page.kind, 9), page.slug)


def write_metadata(projects: list[dict[str, str]], pages: list[Page], downloads: list[Download]) -> None:
    METADATA_DIR.mkdir(parents=True, exist_ok=True)
    PROJECTS_JSON.write_text(
        json.dumps({"projects": projects, "pages": [asdict(page) for page in pages]}, indent=2) + "\n",
        encoding="utf-8",
    )
    DOCUMENTS_JSON.write_text(
        json.dumps([asdict(download) for download in downloads], indent=2) + "\n",
        encoding="utf-8",
    )


def write_checklist(projects: list[dict[str, str]], pages: list[Page], downloads: list[Download]) -> None:
    downloads_by_page: dict[tuple[str, str], list[Download]] = {}
    for download in downloads:
        downloads_by_page.setdefault((download.project_slug, download.page_slug), []).append(download)

    total_size = sum(download.size for download in downloads)
    cached_count = sum(1 for download in downloads if download.size)
    lines = [
        "# IEEE 802.3 AI-Relevant Project Cache Checklist",
        "",
        "Sources:",
    ]
    for project in projects:
        lines.append(f"- {project['title']}: {project['home_url']}")
    lines.extend(
        [
            "",
            f"Generated: {time.strftime('%Y-%m-%d %H:%M:%S %Z')}",
            f"Projects checked: {len(projects)}",
            f"Pages checked: {len(pages)}",
            f"Downloadable links discovered: {len(downloads)}",
            f"Files cached: {cached_count}",
            f"Total cached bytes: {total_size}",
            "",
            "## Project Checklist",
            "",
        ]
    )

    for project in projects:
        project_pages = sorted(
            [page for page in pages if page.project_slug == project["slug"]],
            key=project_sort_key,
        )
        lines.append(f"### {project['slug']} - {project['title']}")
        lines.append("")
        lines.append(f"- Status: {project['status']}")
        lines.append(f"- AI relevance: {project['relevance']}")
        lines.append(f"- [x] Home page: {project['home_url']}")
        lines.append(f"- [x] Public index: {project['public_url']}")
        lines.append("")
        for page in project_pages:
            page_downloads = sorted(
                downloads_by_page.get((page.project_slug, page.slug), []),
                key=lambda item: item.path.lower(),
            )
            lines.append(f"#### {page.slug} - {page.title}")
            lines.append("")
            lines.append(f"- [x] Parent page: {page.url}")
            lines.append(f"- [x] Cached parent HTML: `{page.path}`")
            lines.append(f"- [x] Cached downloadable materials: {len(page_downloads)} files")
            lines.append("")
            for download in page_downloads:
                checkbox = "x" if download.size else " "
                size = f"{download.size:,} bytes" if download.size else "not cached"
                note = f" Note: {download.note}" if download.note else ""
                lines.append(
                    f"- [{checkbox}] `{download.path}` ({size}) - [{download.title}]({download.url}){note}"
                )
            lines.append("")

    CHECKLIST.write_text("\n".join(lines), encoding="utf-8")


def main() -> int:
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    all_pages: list[Page] = []
    all_downloads: list[Download] = []
    for project in PROJECTS:
        pages, downloads = discover_project(project)
        all_pages.extend(pages)
        all_downloads.extend(downloads)
    write_metadata(PROJECTS, all_pages, all_downloads)
    write_checklist(PROJECTS, all_pages, all_downloads)
    print(f"Wrote {CHECKLIST.relative_to(ROOT)}", flush=True)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
