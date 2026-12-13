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
    bg, fg, muted, border, panel = (
        ("#0C1427", "#F3F6FF", "#B8C5DC", "#344760", "#142239") if dark else
        ("#F5F8FE", "#17233F", "#435574", "#CAD6E8", "#FFFFFF")
    )
    accents = ("#70F2CB", "#C5AEFF") if dark else ("#016453", "#5D3CB0")
    out = [
        '<svg xmlns="http://www.w3.org/2000/svg" width="960" height="248" viewBox="0 0 960 248" role="img" aria-label="Public project activity: stars, forks and latest stable release">',
        f'<rect x="1" y="1" width="958" height="246" rx="22" fill="{bg}" stroke="{border}" stroke-width="2"/>',
        f'<g font-family="Arial,sans-serif" fill="{fg}">',
    ]

    def label(x, y, value, color=fg, size=25, weight="400"):
        out.append(f'<text x="{x}" y="{y}" fill="{color}" font-size="{size}" font-weight="{weight}">{escape(str(value))}</text>')

    label(42, 45, "PROJECT", muted, 20, "700")
    label(316, 45, "STARS", muted, 20, "700")
    label(451, 45, "FORKS", muted, 20, "700")
    label(594, 45, "LATEST STABLE RELEASE", muted, 20, "700")
    for i, (name, stars, forks, release) in enumerate(rows):
        y = 62 + i * 87
        accent = accents[i % len(accents)]
        out.append(f'<rect x="22" y="{y}" width="916" height="73" rx="13" fill="{panel}" stroke="{border}"/>')
        out.append(f'<rect x="35" y="{y + 23}" width="5" height="27" rx="2.5" fill="{accent}"/>')
        label(53, y + 47, {"piko": "Piko", "cloudsub": "CloudSub"}.get(name, name), accent, 33, "700")
        label(316, y + 46, f"{stars:,}", fg, 29, "700")
        label(451, y + 46, f"{forks:,}", fg, 29, "700")
        tag = str(release)
        label(594, y + 45, tag if len(tag) <= 24 else tag[:21] + "…", fg, 26, "700")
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
