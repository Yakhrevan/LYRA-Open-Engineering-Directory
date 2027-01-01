#!/usr/bin/env python3
"""Validate the human-edited TSV and generate a GitHub-readable directory.

Python standard library only; reproducible output for offline and CI use.
"""

from __future__ import annotations

import csv
import html
import io
import json
import re
from collections import Counter, defaultdict
from datetime import date
from pathlib import Path
from urllib.parse import urlsplit

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "catalog" / "tools.tsv"
COLUMNS = [
    "category", "name", "official_url", "source_url", "license",
    "license_scope", "maturity", "ubuntu_support", "notes",
]
MATURITY = {"Established", "Active", "Emerging", "Experimental", "Research", "Legacy"}
RESTRICTED = "Restricted AI 3D"


def load_catalog() -> list[dict[str, str]]:
    with SOURCE.open(encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle, delimiter="\t")
        if reader.fieldnames != COLUMNS:
            raise ValueError(f"Expected columns {COLUMNS}; got {reader.fieldnames}")
        rows = list(reader)
    if not rows:
        raise ValueError("Catalog must have at least one entry")
    names: set[str] = set()
    for index, row in enumerate(rows, 2):
        if None in row or any(not v or not v.strip() for v in row.values()):
            raise ValueError(f"Line {index}: missing field or unexpected tab")
        slug = row["name"].casefold().strip()
        if slug in names:
            raise ValueError(f"Line {index}: duplicate name {row['name']}")
        names.add(slug)
        if row["maturity"] not in MATURITY:
            raise ValueError(f"Line {index}: invalid maturity {row['maturity']}")
        for url_field in ("official_url", "source_url"):
            value = urlsplit(row[url_field])
            if value.scheme != "https" or not value.netloc or " " in row[url_field]:
                raise ValueError(f"Line {index}: invalid {url_field} URL")
        if row["category"] == RESTRICTED and "NOT OSI" not in row["license_scope"]:
            raise ValueError(f"Line {index}: restricted model must disclose terms")
    if len({r["category"] for r in rows}) < 10:
        raise ValueError("Expected broad categorization")
    return rows


def md_escape(text: str) -> str:
    return text.replace("|", r"\|").replace("\n", " ")


def slugify(s: str) -> str:
    return re.sub(r"[^a-z0-9-]", "", re.sub(r"\s+", "-", s.lower()))


def render_readme(rows: list[dict[str, str]]) -> str:
    grouped = defaultdict(list)
    for row in rows:
        grouped[row["category"]].append(row)
    generated = date(2026, 12, 1).isoformat()  # catalog's declared snapshot, not runtime date
    total = len(rows)
    strict = sum(r["category"] != RESTRICTED for r in rows)
    lines = [
        "# LYRA Open Engineering Directory",
        "",
        f"> **{total} projects** across **{len(grouped)} categories** · **{strict} open-source / openly developed** entries and **{total-strict} explicitly restricted-model** entries · Snapshot: {generated}.",
        "",
        "A curated starting point for robotics developers, CAD designers, electronics engineers,",
        "simulation researchers and Ubuntu users. Every entry has a homepage, an upstream source",
        "link, a license label/scope, a qualitative maturity indicator and a Linux support note.",
        "",
        "**[Interactive offline directory](index.html)** (download/clone and open `index.html` in a browser) · [CSV](catalog/tools.csv) · [Raw TSV](catalog/tools.tsv) · [JSON](catalog/tools.json) · [Ubuntu/ROS 2 notes](docs/UBUNTU_AND_ROS2.md) · [Contributing](CONTRIBUTING.md)",
        "",
        "> [!IMPORTANT]",
        "> This is a maintained **curated list**, not proof that every repository is actively maintained, every URL resolves today, or every component is OSI-licensed.",
        "> License labels summarize upstream claims and require checking the exact upstream LICENSE, model weights, assets and dependencies before redistribution or commercial work.",
        "> `Check upstream LICENSE` identifies unverified licenses; `Restricted AI 3D` is **not** presented as true open-source.",
        "",
        "## Quick start for ROS 2 Humble / Ubuntu 22.04",
        "",
        "- **ROS simulation:** Gazebo **Fortress** is the recommended pairing for ROS 2 Humble (see [Gazebo compatibility](https://gazebosim.org/docs/fortress/ros_installation/)). Gazebo Classic has reached end of life.",
        "- **Mechanical design:** FreeCAD + CadQuery or SolidCraft experimentation.",
        "- **World authoring:** Blender meshes + Gazebo SDF worlds, with collisions, inertia, lights and sensor plugins explicitly configured.",
        "- **PCBs:** KiCad and ngspice. **ROS navigation:** Nav2, MoveIt 2 and ros2_control.",
        "- **AI generation:** TRELLIS typically requires NVIDIA CUDA (16 GB+ VRAM); TRELLIS.2 typically requires 24 GB+; do not assume an Intel iGPU can run them.",
        "- **Raspberry Pi:** generate heavy meshes on a workstation; run reduced-poly / compressed-texture worlds and headless ROS nodes on the Pi.",
        "",
        "## What these columns mean",
        "",
        "- **License:** broad upstream license identifier, **not legal advice**. `Mixed`, `primarily`, and `check upstream` intentionally avoid false certainty.",
        "- **Maturity:** editorial estimate, **not** a measured current health or release score: Established = long-lived; Active = usable and maintained recently; Emerging = promising newer app; Research = research-focused; Experimental = early; Legacy = older, maintenance uncertain.",
        "- **Ubuntu support:** expected route (native Linux, Python/Linux, browser, source build, or GPU-specific). **Not** a guarantee of Ubuntu 22.04 package availability.",
        "- **Official / Source:** upstream homepage and the developer's code-host URL. Many original projects use GitLab, SourceForge or another host rather than GitHub.",
        "",
        "## Categories",
        "",
    ]
    for category, items in grouped.items():
        lines.append(f"- [{category}](#{slugify(category)}) ({len(items)})")
    lines += ["", "## Directory", ""]
    for category, items in grouped.items():
        lines.extend([
            f"### {category}", "",
            "| Project | License / scope | Maturity | Ubuntu | Use |",
            "|---|---|---|---|---|",
        ])
        for r in items:
            site = f"[{md_escape(r['name'])}]({r['official_url']})"
            source = f"[source]({r['source_url']})"
            license_str = md_escape(r["license"] + " · " + r["license_scope"])
            lines.append("| " + " | ".join((
                f"{site} · {source}", license_str, r["maturity"], md_escape(r["ubuntu_support"]), md_escape(r["notes"])
            )) + " |")
        lines.append("")
    lines.extend([
        "## Verification and maintenance", "",
        "1. Open the official project website, its source repository and its `LICENSE` file. Verify that code, weights, textures, plugins and bundled runtime dependencies all permit your intended use.",
        "2. Check its latest release/commit and actual Ubuntu 22.04 installation path; update `maturity` and `ubuntu_support` accordingly.",
        "3. Edit `catalog/tools.tsv`, then run `python3 scripts/build.py`. Do not manually change generated README, JSON or HTML.",
        "4. Submit an upstream-supported correction with links or add a tool following [CONTRIBUTING.md](CONTRIBUTING.md).", "",
        "The snapshot was assembled using official project sources and selected upstream checks. It is not a complete live per-entry license or security audit.", "",
        "---",
        "*Maintained by **Yakhrevan Sriramkumar** (**LYRA Technologies**) • Brand System: [LYRA-Brand-System](https://github.com/Yakhrevan/LYRA-Brand-System)*", "",
    ])
    return "\n".join(lines)


def render_html(rows: list[dict[str, str]]) -> str:
    categories = sorted(set(r["category"] for r in rows))
    payload = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", "\\u003c")
    options = "\n".join(f'<option value="{html.escape(cat, quote=True)}">{html.escape(cat)}</option>' for cat in categories)
    return """<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<meta name="description" content="Search open-source engineering, CAD, EDA, CAE, robotics and 3D tools by license, maturity and Ubuntu support.">
<title>LYRA | Open Engineering Directory</title>
<style>
:root{font-family:Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,Roboto,sans-serif;color:#1d2939;background:#f7f9fc}
*{box-sizing:border-box}body{margin:0}a{color:#185abc;text-decoration:none}a:hover{text-decoration:underline}
header{background:#101b2d;color:#f5f9ff;padding:48px max(22px,calc((100vw - 1180px)/2)) 34px}
.eyebrow{font-size:12px;letter-spacing:.14em;text-transform:uppercase;color:#9dc3ee;font-weight:700}
h1{font-size:clamp(29px,4.1vw,52px);letter-spacing:-.04em;margin:12px 0;line-height:1.1}
header p{color:#c0cfe2;max-width:680px;line-height:1.65;margin:0}
header a{color:#cae4ff}main{max-width:1200px;margin:auto;padding:28px 22px 72px}
.stats{display:flex;gap:10px;flex-wrap:wrap;margin:20px 0}.pill{border-radius:50px;background:#223553;border:1px solid #395373;padding:8px 14px;font-size:13px;color:#dce9fa}
.note{background:#fff8e6;border:1px solid #ffe0a0;border-radius:14px;padding:15px 18px;font-size:14px;color:#5b430c;line-height:1.5;margin-bottom:20px}
.filters{display:grid;grid-template-columns:minmax(200px,2fr) repeat(3,minmax(150px,1fr));gap:10px;margin-bottom:13px}
label{display:block;font-size:12px;font-weight:700;color:#52637b;margin-bottom:6px}input,select{width:100%;border:1px solid #ccd5df;border-radius:9px;background:#fff;color:#243248;font:inherit;padding:11px 12px}
input:focus,select:focus{outline:3px solid #bed7ff;outline-offset:1px}button{cursor:pointer;background:#fff;border:1px solid #ccd5df;border-radius:9px;padding:10px 14px;color:#243248;font:inherit}
.toolbar{display:flex;align-items:center;justify-content:space-between;flex-wrap:wrap;gap:10px;color:#52637b;font-size:14px;margin:18px 0}
.tablewrap{overflow:auto;border-radius:14px;background:#fff;border:1px solid #dce3ee;box-shadow:0 4px 18px #18233a08}
table{border-collapse:collapse;width:100%;font-size:14px;min-width:970px}th{text-align:left;background:#eef3fa;padding:14px;border-bottom:1px solid #dce3ee;position:sticky;top:0;color:#354966;font-size:12px;text-transform:uppercase;letter-spacing:.04em}
td{vertical-align:top;padding:15px 14px;border-bottom:1px solid #edf0f4;line-height:1.45}tr:last-child td{border-bottom:none}tr:hover{background:#f8fbff}
.project{font-weight:700;font-size:15px}.sub{font-size:12px;color:#667990;margin-top:4px;max-width:330px}.links{display:flex;gap:12px;font-size:12px;margin-top:6px}
.tag{display:inline-block;border-radius:5px;padding:3px 7px;font-weight:600;background:#edf3fc;color:#385781;font-size:12px}.warn{background:#fff0df;color:#915b17}
.restricted{background:#fff7f3}footer{max-width:1200px;margin:auto;padding:0 22px 40px;font-size:13px;color:#667990;line-height:1.6}
@media(max-width:850px){.filters{grid-template-columns:1fr 1fr}.filters>div:first-child{grid-column:1/-1}header{padding:38px 22px 30px}}
@media(max-width:460px){.filters{grid-template-columns:1fr}.filters>div:first-child{grid-column:auto}.stats{gap:6px}.pill{padding:6px 9px}}
</style></head><body>
<header><div class="eyebrow">LYRA · Open Engineering</div><h1>Discover tools. Build anything.</h1>
<p>A curated, filterable engineering directory for CAD, simulation, robotics, electronics, 3D environments and AI generation. No commercial listings disguised as fully open source.</p>
<div class="stats"><span class="pill" id="totalCount"></span><span class="pill" id="categoryCount"></span><span class="pill">Ubuntu-focused</span><span class="pill">Snapshot: 1 Dec 2026</span></div>
<a href="README.md">GitHub-readable catalog</a> · <a href="catalog/tools.csv">CSV</a> · <a href="catalog/tools.tsv">TSV</a> · <a href="catalog/tools.json">JSON</a></header>
<main><div class="note"><strong>License honesty:</strong> "Check upstream", "mixed" and "primarily" signal uncertainty. The Restricted AI 3D category contains source-available models with non-OSI licenses and is clearly separated. Check all upstream code, model, dependency and asset licenses before reuse. Maturity is editorial; Ubuntu support is expected, not installation-tested.</div>
<div class="filters"><div><label for="search">Search project, description or license</label><input id="search" type="search" placeholder="e.g. CAD, LiDAR, GPL, NVIDIA…" autocomplete="off"></div>
<div><label for="category">Category</label><select id="category"><option value="">All categories</option>""" + options + """</select></div>
<div><label for="maturity">Maturity</label><select id="maturity"><option value="">Any maturity</option><option>Established</option><option>Active</option><option>Emerging</option><option>Research</option><option>Experimental</option><option>Legacy</option></select></div>
<div><label for="ubuntu">Ubuntu support</label><select id="ubuntu"><option value="">Any route</option><option value="native">Native Linux</option><option value="python">Python/Linux</option><option value="cuda">NVIDIA CUDA</option><option value="browser">Browser</option><option value="docker">Docker</option><option value="source">Source build</option></select></div></div>
<div class="toolbar"><span id="resultCount" aria-live="polite"></span><button id="reset" type="button">Clear filters</button></div>
<div class="tablewrap"><table><thead><tr><th>Project / official links</th><th>Category</th><th>License & scope</th><th>Maturity</th><th>Ubuntu support</th></tr></thead><tbody id="results"></tbody></table></div></main>
<footer>Community-curated reference; not legal, security, or installation certification. Please verify upstream URLs and licenses before production use. Source catalog: <a href="catalog/tools.tsv">tools.tsv</a>.</footer>
<script id="catalog" type="application/json">""" + payload + """</script>
<script>
const projects=JSON.parse(document.getElementById('catalog').textContent);
const $=id=>document.getElementById(id);
const make=(tag,attrs={},content='')=>{const e=document.createElement(tag);for(const [k,v] of Object.entries(attrs))e.setAttribute(k,v);e.textContent=content;return e};
function redraw(){const q=$('search').value.toLowerCase().trim(),cat=$('category').value,mat=$('maturity').value,ubuntu=$('ubuntu').value.toLowerCase();const filtered=projects.filter(p=>(!cat||p.category===cat)&&(!mat||p.maturity===mat)&&(!ubuntu||p.ubuntu_support.toLowerCase().includes(ubuntu))&&(!q||Object.values(p).join(' ').toLowerCase().includes(q)));const tbody=$('results');tbody.replaceChildren();for(const p of filtered){const tr=document.createElement('tr');if(p.category==='Restricted AI 3D')tr.className='restricted';const project=make('td');project.appendChild(make('a',{href:p.official_url,target:'_blank',rel:'noopener noreferrer',class:'project'},p.name));project.appendChild(make('div',{class:'sub'},p.notes));const links=make('div',{class:'links'});links.appendChild(make('a',{href:p.source_url,target:'_blank',rel:'noopener noreferrer'},'Source code ↗'));project.appendChild(links);tr.append(project,make('td',{},p.category));const license=make('td');license.appendChild(make('span',{class:'tag'+(p.category==='Restricted AI 3D'?' warn':'')},p.license));license.appendChild(make('div',{class:'sub'},p.license_scope));tr.appendChild(license);tr.append(make('td',{},p.maturity),make('td',{},p.ubuntu_support));tbody.appendChild(tr)}$('resultCount').textContent=filtered.length+' of '+projects.length+' projects';}
$('totalCount').textContent=projects.length+' projects';$('categoryCount').textContent=new Set(projects.map(x=>x.category)).size+' categories';['search','category','maturity','ubuntu'].forEach(id=>$(id).addEventListener('input',redraw));$('reset').addEventListener('click',()=>{['search','category','maturity','ubuntu'].forEach(id=>$(id).value='');redraw()});redraw();
</script></body></html>
"""


def build() -> None:
    rows = load_catalog()
    (ROOT / "catalog" / "tools.csv").write_text(render_csv(rows), encoding="utf-8")
    (ROOT / "catalog" / "tools.json").write_text(json.dumps(rows, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    (ROOT / "README.md").write_text(render_readme(rows), encoding="utf-8")
    (ROOT / "index.html").write_text(render_html(rows), encoding="utf-8")
    counts = Counter(r["category"] for r in rows)
    print(f"Generated {len(rows)} projects in {len(counts)} categories: {dict(counts)}")


def render_csv(rows: list[dict[str, str]]) -> str:
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=COLUMNS, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()


if __name__ == "__main__":
    build()
