from __future__ import annotations

import json
import re
from pathlib import Path

project = "openblas_buildsys_snips"
copyright = "2024, Rohit Goswami"
author = "Rohit Goswami"
release = "0.1.1"

SITE_URL = "https://haozeke.github.io/openblas_buildsys_snips/"
SITE_NAME = "OpenBLAS Meson Build Generators"
DEFAULT_DESCRIPTION = (
    "Reference documentation, parser utilities, and retained build examples for "
    "translating OpenBLAS Makefile and CMake rules into Meson build files."
)
OG_IMAGE_URL = f"{SITE_URL}_static/og-card.png"
OG_IMAGE_ALT = "OpenBLAS Meson Build Generators documentation preview card"
_TAG_RE = re.compile(r"<[^>]+>")
_SPACE_RE = re.compile(r"\s+")
_SITEMAP_EXCLUDE = {"search.html", "genindex.html", "py-modindex.html"}

extensions = [
    "myst_parser",
    "autodoc2",
    "sphinx.ext.napoleon",
    "sphinx.ext.intersphinx",
    "sphinx.ext.todo",
    "sphinx.ext.githubpages",
    "sphinx_contributors",
    "sphinx_copybutton",
    "sphinx_design",
    "sphinxcontrib.spelling",
]

autodoc2_render_plugin = "myst"
autodoc2_packages = [
    f"../../src/{project}",
]

myst_enable_extensions = [
    "deflist",
]

intersphinx_mapping = {
    "python": ("https://docs.python.org/3/", None),
}

templates_path = ["_templates"]
exclude_patterns = [".well-known"]

html_theme = "furo"
html_title = SITE_NAME
html_baseurl = SITE_URL
html_static_path = ["_static"]
html_extra_path = ["_extra"]
html_js_files = [
    ("webmcp.js", {"defer": "defer"}),
    (
        "https://antics-api.turtletech.us/antics.js",
        {"defer": "defer", "data-token": "7d9abf0cc30b4d2c949be94f1b90e9af"},
    ),
]


def _canonical_url(pagename: str) -> str:
    if pagename == "index":
        return SITE_URL
    if pagename.endswith("/index"):
        return f"{SITE_URL}{pagename[: -len('index')]}"
    return f"{SITE_URL}{pagename}.html"


def _page_description(pagename: str, context: dict[str, object]) -> str:
    meta = context.get("meta")
    if isinstance(meta, dict):
        desc = meta.get("description")
        if isinstance(desc, str) and desc.strip():
            return _SPACE_RE.sub(" ", desc.strip())[:160]
    if pagename == "index":
        return DEFAULT_DESCRIPTION
    body = context.get("body")
    if isinstance(body, str):
        for match in re.finditer(r"<p>(.*?)</p>", body, re.DOTALL):
            plain = _SPACE_RE.sub(" ", _TAG_RE.sub("", match.group(1))).strip()
            if len(plain) >= 30:
                return plain[:160]
    return DEFAULT_DESCRIPTION


def _inject_page_metadata(
    app: object,
    pagename: str,
    templatename: str,
    context: dict[str, object],
    doctree: object,
) -> None:
    canonical = _canonical_url(pagename)
    description = _page_description(pagename, context)
    raw_title = context.get("title")
    plain_title = (
        _SPACE_RE.sub(" ", _TAG_RE.sub("", str(raw_title))).strip()
        if raw_title
        else SITE_NAME
    )
    og_title = SITE_NAME if pagename == "index" else f"{plain_title} | {SITE_NAME}"
    json_ld: dict[str, object]
    if pagename == "index":
        json_ld = {
            "@context": "https://schema.org",
            "@type": "SoftwareSourceCode",
            "name": project,
            "alternateName": SITE_NAME,
            "description": description,
            "url": canonical,
            "codeRepository": "https://github.com/HaoZeke/openblas_buildsys_snips",
            "programmingLanguage": "Python",
            "license": "https://opensource.org/licenses/MIT",
            "author": {
                "@type": "Person",
                "name": "Rohit Goswami",
                "url": "https://rgoswami.me/",
            },
        }
    else:
        json_ld = {
            "@context": "https://schema.org",
            "@type": "TechArticle",
            "headline": plain_title,
            "description": description,
            "url": canonical,
            "isPartOf": {
                "@type": "WebSite",
                "name": SITE_NAME,
                "url": SITE_URL,
            },
            "author": {
                "@type": "Person",
                "name": "Rohit Goswami",
                "url": "https://rgoswami.me/",
            },
        }
    context["page_canonical_url"] = canonical
    context["page_meta_description"] = description
    context["page_og_title"] = og_title
    context["page_og_image"] = OG_IMAGE_URL
    context["page_og_image_alt"] = OG_IMAGE_ALT
    context["page_site_name"] = SITE_NAME
    context["page_json_ld"] = json.dumps(json_ld, separators=(",", ":"))


def _write_sitemap(app: object, exception: object) -> None:
    if exception is not None:
        return
    outdir = Path(getattr(app, "outdir"))
    urls: list[str] = []
    for html_file in sorted(outdir.rglob("*.html")):
        rel = html_file.relative_to(outdir).as_posix()
        if rel in _SITEMAP_EXCLUDE or rel.startswith("_"):
            continue
        if rel == "index.html":
            loc = SITE_URL
        elif rel.endswith("/index.html"):
            loc = f"{SITE_URL}{rel[: -len('index.html')]}"
        else:
            loc = f"{SITE_URL}{rel}"
        urls.append(loc)
    lines = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    for loc in urls:
        lines.append(f"  <url><loc>{loc}</loc></url>")
    lines.append("</urlset>")
    (outdir / "sitemap.xml").write_text("\n".join(lines) + "\n", encoding="utf-8")


def _publish_well_known(app: object, exception: object) -> None:
    if exception is not None:
        return
    import shutil

    src_dir = Path(getattr(app, "confdir")) / "_extra" / ".well-known"
    out_dir = Path(getattr(app, "outdir"))
    if src_dir.is_dir():
        shutil.copytree(src_dir, out_dir / ".well-known", dirs_exist_ok=True)
    (out_dir / ".nojekyll").touch()


def setup(app: object) -> dict[str, object]:
    app.connect("html-page-context", _inject_page_metadata)
    app.connect("build-finished", _write_sitemap)
    app.connect("build-finished", _publish_well_known)
    return {"parallel_read_safe": True, "parallel_write_safe": True}
