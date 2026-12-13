"""Generate bilingual, theme-aware SVGs using public repository data only."""
import json
from pathlib import Path
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from xml.sax.saxutils import escape
import xml.etree.ElementTree as ET

REPOS = ("piko", "cloudsub")
ROOT = Path(__file__).resolve().parents[1]


def api(path, allow_missing=False):
    request = Request("https://api.github.com" + path, headers={
        "Accept": "application/vnd.github+json",
        "User-Agent": "lj487-profile-dashboard",
        "X-GitHub-Api-Version": "2022-11-28",
    })
    try:
        with urlopen(request, timeout=30) as response:
            return json.load(response)
    except HTTPError as exc:
        if allow_missing and exc.code == 404:
            return None
        raise


def collect():
    rows = []
    for name in REPOS:
        base = "/repos/lj487/" + name
        repo = api(base)
        if repo.get("private") or repo.get("visibility") != "public":
            raise RuntimeError("Featured repository must be public")
        release = api(base + "/releases/latest", allow_missing=True)
        rows.append((name, repo["stargazers_count"], repo["forks_count"],
                     release["tag_name"] if release else "—"))
    return rows


def render(rows, dark=False):
    bg, fg, muted, border, accent = (
        ("#0d1117", "#f0f6fc", "#9198a1", "#30363d", "#58a6ff") if dark else
        ("#ffffff", "#1f2328", "#59636e", "#d1d9e0", "#0969da")
    )
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="720" height="204" viewBox="0 0 720 204" role="img" aria-label="Public project dashboard">',
        f'<rect x="0.5" y="0.5" width="719" height="203" rx="12" fill="{bg}" stroke="{border}"/>',
        f'<g font-family="Arial,Noto Sans CJK SC,Microsoft YaHei,sans-serif" font-size="15" fill="{fg}">',
    ]
    def label(x, y, value, color=fg, size=15, weight="400"):
        out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>')
    label(24, 31, "公开项目 / PUBLIC PROJECTS", accent, 15, "600")
    for x, cn, en in [(24, "仓库", "Repository"), (230, "收藏", "Stars"), (320, "派生", "Forks"), (410, "最新正式版本", "Latest stable release")]:
        label(x, 60, cn, muted, 13)
        label(x, 77, en, muted, 12)
    for i, (name, stars, forks, release) in enumerate(rows):
        y = 118 + i * 44
        out.append(f'<path d="M24 {y-25} H696" stroke="{border}"/>')
        label(24, y, name, accent, 16, "600")
        label(230, y, stars)
        label(320, y, forks)
        tag = str(release)
        label(410, y, tag if len(tag) <= 32 else tag[:29] + "…", fg, 14)
    out.extend(["</g>", "</svg>"])
    return "\n".join(out) + "\n"


def write(rows):
    (ROOT / "assets").mkdir(exist_ok=True)
    for theme in ("light", "dark"):
        data = render(rows, theme == "dark")
        ET.fromstring(data)
        (ROOT / "assets" / f"projects-{theme}.svg").write_text(data, encoding="utf-8")


if __name__ == "__main__":
    write(collect())
