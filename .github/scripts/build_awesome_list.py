#!/usr/bin/env python3
"""Generate clean NTUMARS-style README.md with shields.io badges directly from
paper/references.bib, docs/assets/data/evidence.json, and optional manifests."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path
from urllib.parse import quote

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
BIB_PATH = REPO_ROOT / "paper" / "references.bib"
EVIDENCE_PATH = REPO_ROOT / "docs" / "assets" / "data" / "evidence.json"
RECENT_PATH = Path(__file__).resolve().parent / "recent_papers.json"
RESOURCES_PATH = Path(__file__).resolve().parent / "resources_manifest.json"
OUT_PATH = REPO_ROOT / "README.md"

REPO_URL = "https://github.com/Dracoxa/World-Models-for-Physical-Survey"
SITE_BASE = "https://dracoxa.github.io/World-Models-for-Physical-Survey"
EXPLORER_BASE = f"{SITE_BASE}/explorer.html"

USE_META = [
    (
        "representation",
        "01. Predictive Representations & Dynamics",
        "§2",
        "What information must a world model preserve for decision-making?",
    ),
    (
        "train",
        "02. Policy Training & Imagined Experience",
        "§3.1",
        "Can predicting the future improve a policy that acts without generating it?",
    ),
    (
        "plan",
        "03. Planning & Candidate Selection",
        "§3.2",
        "How can predicted outcomes help select better actions?",
    ),
    (
        "generate",
        "04. Action Generation & World–Action Models",
        "§3.3",
        "How do world models participate in generating actions?",
    ),
    (
        "assess",
        "05. Policy Evaluation & Offline Assessment",
        "§3.4",
        "Can simulated outcomes predict real policy performance?",
    ),
    (
        "execute",
        "06. Runtime Intervention & Safety",
        "§3.5",
        "Can predictions arrive in time to correct an action?",
    ),
]

SURVEY_KEYS = {
    "hou2026survey",
    "kirchner2026physicalai",
    "lu2026survey",
    "shen2026wamsurvey",
    "wang2026manipulationsurvey",
    "yao2026actionablesurvey",
    "jena2026evaluation",
    "moerland2023mbrlsurvey",
    "garcia2015saferlsurvey",
}

BENCHMARK_KEYS = {
    "robotwinBoard",
    "robotwinPaper",
    "robodojoBoard",
    "robodojoPaper",
    "khazatsky2024droid",
    "oxe2024",
    "liu2023libero",
    "mees2022calvin",
    "bear2021physion",
    "bordes2025intphys2",
    "shang2026worldarena",
    "shang2026worldarena2",
    "fan2026wowworldeval",
    "liang2026worldlens",
    "wang2024grutopia",
    "zhou2026physinone",
    "oforiampofo2026reboot",
    "liu2026liberorecover",
    "yan2026vlafixbench",
    "lee2026stagewise",
    "zhang2026wamrobustness",
}

LEADERBOARD_KEYS = {"robotwinBoard", "robodojoBoard"}

SAFETY_CONTROL_KEYS = {
    "kim2024openvla",
    "ames2019cbf",
    "berkenkamp2017safe",
    "wabersich2021psf",
    "thananjeyan2021recovery",
    "hoque2022thriftydagger",
    "ren2023knowno",
    "xu2026agentchord",
    "yin2026whirl",
    "zeng2026vifailback",
}

KNOWN_SHORT_NAMES = {
    "sutton1991dyna": "Dyna",
    "ha2018worldmodels": "World Models",
    "hafner2019planet": "PlaNet",
    "hafner2020dreamer": "Dreamer",
    "hafner2021dreamerv2": "DreamerV2",
    "hafner2025dreamerv3": "DreamerV3",
    "chua2018pets": "PETS",
    "janner2019mbpo": "MBPO",
    "sanchez2020gns": "GNS",
    "pfaff2021meshgraphnets": "MeshGraphNets",
    "kipf2020cswm": "C-SWM",
    "du2023unipi": "UniPi",
    "yang2024unisim": "UniSim",
    "bar2025nwm": "NWM",
    "wang2024drivewm": "Drive-WM",
    "yang2025driveoccworld": "Drive-OccWorld",
    "ebert2018visualforesight": "Visual Foresight",
    "thomas2021smbpo": "SMBPO",
    "berkenkamp2017safe": "Safe MBRL",
    "wabersich2021psf": "PSF",
    "ames2019cbf": "CBF",
    "xu2026agentchord": "AgentChord",
    "zeng2026vifailback": "ViFailback",
    "yin2026whirl": "WHIRL",
    "ren2023knowno": "KnowNo",
    "goswami2025dexwm": "DexWM",
    "feng2026tasksufficient": "Task-Sufficient WM",
    "chen2026worldsync": "WorldSync",
    "yan2026vlafixbench": "VLAFixBench",
    "zhao2026geometricverification": "GeoBoN",
    "vpp2": "VPP2",
    "xwam": "X-WAM",
    "fourdwam": "4D-WAM",
    "openwam": "OpenWAM",
    "ye2026dreamzero": "DreamZero",
    "heiden2020augmenting": "NeuralSim",
    "wu2023slotformer": "SlotFormer",
    "robotwinBoard": "RoboTwin 2.0 Leaderboard",
    "robodojoBoard": "RoboDojo Leaderboard",
}


def shield(label: str, message: str, color: str, url: str, logo: str = "") -> str:
    """Build a crisp shields.io flat badge markdown link."""
    def enc(s: str) -> str:
        s = s.replace("-", "--").replace("_", "__")
        return quote(s, safe="")

    qs = "style=flat"
    if logo:
        qs += f"&logo={quote(logo)}&logoColor=white"
    img = f"https://img.shields.io/badge/{enc(label)}-{enc(message)}-{color}?{qs}"
    return f"[![{label}]({img})]({url})"


def clean_tex(text: str) -> str:
    if not text:
        return ""
    text = text.replace("---", "—").replace("--", "–")
    text = re.sub(r"\\emph\{([^}]*)\}", r"\1", text)
    text = re.sub(r"\\texttt\{([^}]*)\}", r"\1", text)
    text = re.sub(
        r"\\(['\"`^~])\{?([a-zA-Z])\}?",
        lambda m: {
            ("'", "a"): "á",
            ("'", "e"): "é",
            ("'", "i"): "í",
            ("'", "o"): "ó",
            ("'", "u"): "ú",
            ('"', "u"): "ü",
            ('"', "o"): "ö",
            ('"', "a"): "ä",
            ("'", "c"): "ć",
            ("~", "n"): "ñ",
        }.get((m.group(1), m.group(2)), m.group(2)),
        text,
    )
    text = text.replace(r"\i", "í").replace(r"\&", "&").replace(r"\%", "%").replace("~", " ")
    text = text.replace("{", "").replace("}", "")
    return re.sub(r"\s+", " ", text).strip()


def short_venue(raw: str, etype: str) -> str:
    s = clean_tex(raw)
    low = s.lower()
    if "computer vision and pattern recognition" in low or "cvpr" in low:
        return "CVPR"
    if "international conference on learning representations" in low or "iclr" in low:
        return "ICLR"
    if "international conference on machine learning" in low or "icml" in low:
        return "ICML"
    if "neural information processing systems" in low or "neurips" in low:
        return "NeurIPS"
    if "conference on robot learning" in low or "corl" in low:
        return "CoRL" if "workshop" not in low else "CoRL-W"
    if "robotics: science and systems" in low or "rss" in low:
        return "RSS"
    if "international conference on robotics and automation" in low or "icra" in low:
        return "ICRA"
    if "european conference on computer vision" in low or "eccv" in low:
        return "ECCV"
    if "aaai" in low:
        return "AAAI"
    if "european control conference" in low:
        return "ECC"
    if "international journal of robotics research" in low:
        return "IJRR"
    if "ieee robotics and automation letters" in low or "ra-l" in low:
        return "RA-L"
    if "journal of machine learning research" in low:
        return "JMLR"
    if "foundations and trends in machine learning" in low:
        return "FnT ML"
    if "discover artificial intelligence" in low:
        return "Discover AI"
    if "frontiers in robotics and ai" in low:
        return "Frontiers"
    if "reinforcement learning journal" in low:
        return "RLJ"
    if low == "nature":
        return "Nature"
    if "ai open" in low:
        return "AI Open"
    if "sigart" in low:
        return "SIGART"
    if "ieee transactions on automatic control" in low:
        return "IEEE TAC"
    if "smartbot" in low:
        return "SmartBot"
    if "arxiv" in low or etype == "misc":
        if "leaderboard" in low or "snapshot" in low:
            return "Leaderboard"
        return "arXiv"
    return s[:20]


def split_method_and_title(key: str, title: str, alias: str = "") -> tuple[str, str]:
    if ":" in title:
        prefix, rest = title.split(":", 1)
        prefix = prefix.strip()
        rest = rest.strip()
        if 2 <= len(prefix) <= 32 and len(prefix.split()) <= 4 and rest:
            return prefix, title
    if alias and len(alias.strip()) <= 32:
        return alias.strip(), title
    if key in KNOWN_SHORT_NAMES:
        return KNOWN_SHORT_NAMES[key], title
    return "", title


def extract_arxiv_id(url: str, eprint: str) -> str:
    for cand in (eprint, url):
        if not cand:
            continue
        m = re.search(r"(\d{4}\.\d{4,5})(v\d+)?", cand)
        if m:
            return m.group(1)
    return ""


def parse_bib(path: Path) -> dict[str, dict]:
    txt = path.read_text(encoding="utf-8")
    entries = re.split(r"\n(?=@)", txt.strip())
    out = {}
    for entry in entries:
        m = re.match(r"@(\w+)\s*\{\s*([^,\s]+)\s*,", entry)
        if not m:
            continue
        etype, key = m.group(1).lower(), m.group(2)

        def field(name: str) -> str:
            fm = re.search(rf"\b{name}\s*=\s*\{{((?:[^{{}}]|\{{[^{{}}]*\}})*)\}}", entry, re.S | re.I)
            if not fm:
                fm = re.search(rf'\b{name}\s*=\s*"([^"]*)"', entry, re.S | re.I)
            if not fm:
                fm = re.search(rf"\b{name}\s*=\s*(\d{{4}})", entry, re.I)
            return fm.group(1).strip() if fm else ""

        url = field("url")
        doi = field("doi")
        eprint = field("eprint")
        archive = field("archiveprefix").lower()
        arxiv_id = extract_arxiv_id(url, eprint)
        arxiv_url = f"https://arxiv.org/abs/{eprint}" if eprint and (archive == "arxiv" or re.match(r"^\d{4}\.\d{4,5}", eprint)) else (url if "arxiv.org" in url else "")

        paper_url = url
        if not paper_url and doi:
            paper_url = f"https://doi.org/{doi}"
        if not paper_url and arxiv_url:
            paper_url = arxiv_url

        raw_venue = field("booktitle") or field("journal") or field("howpublished") or field("note")
        venue = short_venue(raw_venue, etype)
        year = field("year") or "n.d."

        # Build crisp [Venue'YY] or [arXiv'YY.MM] tag
        yy = year[-2:] if len(year) == 4 and year.isdigit() else year
        if venue == "arXiv" and arxiv_id:
            tag_prefix = f"arXiv'{arxiv_id[:2]}.{arxiv_id[2:4]}"
        elif venue == "Leaderboard":
            tag_prefix = f"Leaderboard'{yy}"
        else:
            tag_prefix = f"{venue}'{yy}"

        out[key] = {
            "key": key,
            "type": etype,
            "title": clean_tex(field("title")),
            "year": year,
            "venue": venue,
            "tag_prefix": tag_prefix,
            "paper_url": paper_url,
            "arxiv_id": arxiv_id,
            "arxiv_url": arxiv_url,
        }
    return out


def slugify(heading: str) -> str:
    return re.sub(r"[^a-z0-9\- ]", "", heading.lower()).replace(" ", "-")


def main() -> None:
    bib = parse_bib(BIB_PATH)
    ev = json.loads(EVIDENCE_PATH.read_text(encoding="utf-8"))
    recent_data = json.loads(RECENT_PATH.read_text(encoding="utf-8")) if RECENT_PATH.exists() else {"papers": []}
    res_manifest = json.loads(RESOURCES_PATH.read_text(encoding="utf-8")).get("resources", {}) if RESOURCES_PATH.exists() else {}

    by_use: dict[str, dict[str, list[dict]]] = defaultdict(lambda: defaultdict(list))
    alias_by_key: dict[str, str] = {}
    core_keys: set[str] = set()
    for c in ev["comparisons"]:
        core_keys.add(c["key"])
        by_use[c["use"]][c["key"]].append(c)
        if c.get("alias") and c["key"] not in alias_by_key:
            alias_by_key[c["key"]] = c["alias"]

    summary_map = {row["use_key"]: row for row in ev["summary_by_use"]}
    non_core = set(bib.keys()) - core_keys
    additional_wm = non_core - SURVEY_KEYS - BENCHMARK_KEYS - SAFETY_CONTROL_KEYS

    total_refs = len(bib)
    num_comparisons = len(ev["comparisons"])
    num_support = len(non_core)
    recent_papers = recent_data.get("papers", [])

    # Top header with crisp shields.io badges (HTML inside <p align="center"> for GFM rendering)
    top_badges = "\n".join([
        f'  <a href="{SITE_BASE}/assets/survey.pdf"><img src="https://img.shields.io/badge/Paper-PDF-b31b1b?style=flat" alt="Paper PDF"></a>',
        f'  <a href="{SITE_BASE}/"><img src="https://img.shields.io/badge/Website-Link-1f80c0?style=flat" alt="Project Website"></a>',
        f'  <a href="{EXPLORER_BASE}"><img src="https://img.shields.io/badge/Explorer-{num_comparisons}%20Comparisons-0e8a6d?style=flat" alt="Evidence Explorer"></a>',
        f'  <a href="{SITE_BASE}/assets/Evidence-companion.zip"><img src="https://img.shields.io/badge/Data-Companion-24292f?style=flat&logo=github&logoColor=white" alt="Evidence Data"></a>',
    ])

    lines: list[str] = [
        '<p align="right"><a name="english"></a><a name="chinese"></a><a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>',
        "",
        '<h1 align="center"><a name="world-models-for-physical-ai"></a><img src=".github/assets/survey-globe.svg" width="42" height="42" valign="middle" alt="">&nbsp;&nbsp;Awesome World Models for Physical AI</h1>',
        "",
        '<p align="center"><em>A Survey from Prediction to Decision Utility</em></p>',
        "",
        '<p align="center">',
        top_badges,
        "</p>",
        "",
        "## Contents",
        "",
    ]
    if recent_papers:
        lines.append("- [Recent Papers](#recent-papers)")
    for _, label, _, _ in USE_META:
        lines.append(f"- [{label}](#{slugify(label)})")
    lines.extend([
        f"- [Supporting Literature & Resources ({num_support})](#supporting-literature--resources-{num_support})",
        "- [Contributing](#contributing) · [Citation](#citation)",
        "",
    ])

    def build_badges(key: str, comps: list[dict] | None = None) -> str:
        b = bib[key]
        badges: list[str] = []

        # 1. Venue / Paper badge (when non-arXiv)
        if b["venue"] == "Leaderboard" and b["paper_url"]:
            badges.append(shield("Website", "Leaderboard", "1f80c0", b["paper_url"]))
        elif b["venue"] != "arXiv" and b["paper_url"]:
            badges.append(shield("Paper", b["venue"], "5a626a", b["paper_url"]))

        # 2. arXiv badge (from BibTeX or verified manifest)
        r = res_manifest.get(key, {})
        arxiv_id = b["arxiv_id"] or r.get("arxiv", "")
        arxiv_url = b["arxiv_url"] or (f"https://arxiv.org/abs/{arxiv_id}" if arxiv_id else "")
        if arxiv_id and arxiv_url:
            badges.append(shield("arXiv", arxiv_id, "b31b1b", arxiv_url))
        elif b["venue"] == "arXiv" and b["paper_url"]:
            badges.append(shield("Paper", "arXiv", "b31b1b", b["paper_url"]))

        # 3. Official Code / Project badges (from verified manifest)
        if r.get("code"):
            badges.append(shield("GitHub", "code", "181717", r["code"], logo="github"))
        if r.get("project"):
            badges.append(shield("Website", "page", "1f80c0", r["project"]))

        # 4. Per-record Evidence deep-link badges
        if comps:
            for c in comps:
                rid = c["record_id"]
                eurl = f"{EXPLORER_BASE}?record={rid}#explorer"
                if c["bundled_omitted"]:
                    badges.append(shield("Evidence", f"{rid} · Bundled", "c77d1a", eurl))
                elif c["specific"]:
                    badges.append(shield("Evidence", f"{rid} · Comp", "0e8a6d", eurl))
                elif c["downstream"]:
                    badges.append(shield("Evidence", f"{rid} · Exec", "1f80c0", eurl))
                else:
                    badges.append(shield("Evidence", rid, "6c757d", eurl))

        return " ".join(badges)

    def fmt_item(key: str, comps: list[dict] | None = None) -> str:
        b = bib[key]
        short_name, full_title = split_method_and_title(key, b["title"], alias_by_key.get(key, ""))
        if short_name and short_name != full_title:
            header = f"**[{b['tag_prefix']}] {short_name}** — *{full_title}*"
        else:
            header = f"**[{b['tag_prefix']}] {full_title}**"
        badge_line = build_badges(key, comps)
        return f"- {header}<br>\n  {badge_line}"

    if recent_papers:
        lines.extend(["## Recent Papers", ""])
        for rp in recent_papers:
            tag = f"{rp.get('venue', 'arXiv')}'{str(rp.get('year', ''))[-2:]}"
            name = rp.get("name", "")
            title = rp.get("title", "")
            header = f"**[{tag}] {name}** — *{title}*" if name else f"**[{tag}] {title}**"
            bgs = []
            if rp.get("url"):
                bgs.append(shield("Paper", rp.get("venue", "Link"), "b31b1b", rp["url"]))
            if rp.get("code"):
                bgs.append(shield("GitHub", "code", "181717", rp["code"], logo="github"))
            if rp.get("project"):
                bgs.append(shield("Website", "page", "1f80c0", rp["project"]))
            lines.append(f"- {header}<br>\n  {' '.join(bgs)}")
        lines.append("")

    for use_key, label, sec_ref, guiding_q in USE_META:
        srow = summary_map[use_key]
        c_core = srow["core_papers"]
        c_exec = srow["execution_papers"]
        c_comp = srow["component_papers"]
        c_strict = srow["sensitivity_papers"]
        comp_txt = f"{c_comp} Comp ({c_strict} strict)" if c_comp != c_strict else f"{c_comp} Comp"
        stat_line = (
            f"{sec_ref} · {c_core} studies"
            if c_exec == 0 and c_comp == 0
            else f"{sec_ref} · {c_core} studies · {c_exec} Exec · {comp_txt}"
        )
        lines.extend([
            f"### {label}",
            "",
            f"> *{guiding_q}* ({stat_line})",
            "",
        ])

        items = by_use[use_key]
        sorted_keys = sorted(
            items.keys(),
            key=lambda x: (
                -int(any(c["specific"] and not c["bundled_omitted"] for c in items[x])),
                -int(any(c["specific"] for c in items[x])),
                -int(bib[x]["year"]),
                bib[x]["title"],
            ),
        )
        for k in sorted_keys:
            lines.append(fmt_item(k, items[k]))
        lines.append("")

    lines.extend([
        "---",
        "",
        f"## Supporting Literature & Resources ({num_support})",
        "",
        f"### Surveys & Taxonomies ({len(SURVEY_KEYS)})",
        "",
    ])
    for k in sorted(SURVEY_KEYS, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_item(k))
    lines.append("")

    lines.append(f"### Benchmarks, Datasets & Diagnostics ({len(BENCHMARK_KEYS)})")
    lines.append("")
    for k in sorted(BENCHMARK_KEYS, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_item(k))
    lines.append("")

    lines.append(f"### Foundational & Adjacent World Models / WAMs ({len(additional_wm)})")
    lines.append("")
    for k in sorted(additional_wm, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_item(k))
    lines.append("")

    lines.append(f"### Safety, Failure Recovery & Direct-Policy Controls ({len(SAFETY_CONTROL_KEYS)})")
    lines.append("")
    for k in sorted(SAFETY_CONTROL_KEYS, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_item(k))
    lines.append("")

    lines.extend([
        "---",
        "",
        "## Contributing",
        "",
        "Contributions are warmly welcome! If you notice a missing Physical AI world-model paper, an updated formal proceedings version, "
        f"or an official code repository or project website, please feel free to open an [Issue]({REPO_URL}/issues/new) or submit a Pull Request.",
        "",
        "## Citation",
        "",
        "```bibtex",
        "@article{wmphysicalai2026survey,",
        "  title  = {World Models for Physical AI: A Survey from Prediction to Decision Utility},",
        "  author = {Author details pending},",
        "  year   = {2026},",
        f"  url    = {{{REPO_URL}}}",
        "}",
        "```",
        "",
        "## Star History",
        "",
        '<a href="https://www.star-history.com/#Dracoxa/World-Models-for-Physical-Survey&Date">',
        " <picture>",
        '   <source media="(prefers-color-scheme: dark)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date&theme=dark" />',
        '   <source media="(prefers-color-scheme: light)" srcset="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />',
        '   <img alt="Star History Chart" src="https://api.star-history.com/svg?repos=Dracoxa/World-Models-for-Physical-Survey&type=Date" />',
        " </picture>",
        "</a>",
    ])

    OUT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    covered = core_keys | SURVEY_KEYS | BENCHMARK_KEYS | SAFETY_CONTROL_KEYS | additional_wm
    missing = set(bib.keys()) - covered
    no_url = [k for k, v in bib.items() if not v["paper_url"]]
    record_links = re.findall(r"\?record=(R\d+)", "\n".join(lines))
    print(f"Wrote {OUT_PATH} ({len(lines)} lines)")
    print(f"Total refs: {total_refs} | Covered: {len(covered)} | Missing: {len(missing)} | Missing URL: {no_url}")
    print(f"Deep-linked Explorer records: {len(record_links)} (unique: {len(set(record_links))})")


if __name__ == "__main__":
    main()
