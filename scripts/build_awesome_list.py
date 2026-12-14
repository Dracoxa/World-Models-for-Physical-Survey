#!/usr/bin/env python3
"""Generate AWESOME_LIST.md dynamically from paper/references.bib, evidence.json,
and optional manifests (recent_papers.json, resources_manifest.json)."""

from __future__ import annotations

import json
import re
from collections import defaultdict
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
BIB_PATH = REPO_ROOT / "paper" / "references.bib"
EVIDENCE_PATH = REPO_ROOT / "docs" / "assets" / "data" / "evidence.json"
RECENT_PATH = REPO_ROOT / "scripts" / "recent_papers.json"
RESOURCES_PATH = REPO_ROOT / "scripts" / "resources_manifest.json"
OUT_PATH = REPO_ROOT / "README.md"

REPO_URL = "https://github.com/dracoxa/World-Models-for-Physical-Survey"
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

# Clean canonical method short names when the title does not start with "Name:"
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
    "berkenkamp2017safe": "Safe MBRL (Lyapunov)",
    "wabersich2021psf": "Predictive Safety Filter",
    "ames2019cbf": "Control Barrier Functions",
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
        return "CoRL" if "workshop" not in low else "CoRL Workshop"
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
        return "IEEE RA-L"
    if "journal of machine learning research" in low:
        return "JMLR"
    if "foundations and trends in machine learning" in low:
        return "FnT ML"
    if "discover artificial intelligence" in low:
        return "Discover AI"
    if "frontiers in robotics and ai" in low:
        return "Frontiers in Robotics & AI"
    if "reinforcement learning journal" in low:
        return "RLJ"
    if low == "nature":
        return "Nature"
    if "ai open" in low:
        return "AI Open"
    if "sigart" in low:
        return "ACM SIGART"
    if "ieee transactions on automatic control" in low:
        return "IEEE TAC"
    if "arxiv" in low or etype == "misc":
        if "leaderboard" in low or "snapshot" in low:
            return "Leaderboard"
        return "arXiv"
    return s[:36]


def short_authors(raw: str) -> str:
    parts = [p.strip() for p in re.split(r"\s+and\s+", raw) if p.strip()]
    if not parts:
        return ""

    def last_name(p: str) -> str:
        p = clean_tex(p)
        if "," in p:
            return p.split(",")[0].strip()
        toks = p.split()
        return toks[-1] if toks else p

    if len(parts) == 1:
        return last_name(parts[0])
    if len(parts) == 2:
        return f"{last_name(parts[0])} & {last_name(parts[1])}"
    return f"{last_name(parts[0])} et al."


def split_method_and_title(key: str, title: str, alias: str = "") -> tuple[str, str]:
    """Return (short_name, display_title) for scannable Awesome List entries."""
    if ":" in title:
        prefix, rest = title.split(":", 1)
        prefix = prefix.strip()
        rest = rest.strip()
        if 2 <= len(prefix) <= 32 and len(prefix.split()) <= 4 and rest:
            return prefix, rest
    if alias and len(alias.strip()) <= 32:
        return alias.strip(), title
    if key in KNOWN_SHORT_NAMES:
        return KNOWN_SHORT_NAMES[key], title
    return "", title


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
        if not url and doi:
            url = f"https://doi.org/{doi}"
        if not url and eprint and (archive == "arxiv" or re.match(r"^\d{4}\.\d{4,5}", eprint)):
            url = f"https://arxiv.org/abs/{eprint}"
        raw_venue = field("booktitle") or field("journal") or field("howpublished") or field("note")
        out[key] = {
            "key": key,
            "type": etype,
            "title": clean_tex(field("title")),
            "authors": short_authors(field("author")),
            "year": field("year") or "n.d.",
            "venue": short_venue(raw_venue, etype),
            "url": url,
        }
    return out


def slugify(heading: str) -> str:
    return re.sub(r"[^a-z0-9\- ]", "", heading.lower()).replace(" ", "-")


def main() -> None:
    bib = parse_bib(BIB_PATH)
    ev = json.loads(EVIDENCE_PATH.read_text(encoding="utf-8"))
    recent_data = json.loads(RECENT_PATH.read_text(encoding="utf-8")) if RECENT_PATH.exists() else {"last_updated": "", "papers": []}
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
    num_leaderboards = len(LEADERBOARD_KEYS & set(bib.keys()))
    num_papers = total_refs - num_leaderboards
    num_core = len(core_keys)
    num_comparisons = len(ev["comparisons"])
    num_support = len(non_core)
    last_updated = recent_data.get("last_updated") or ev["meta"].get("evidence_map_date", "")
    recent_papers = recent_data.get("papers", [])

    lines: list[str] = [
        '<p align="right"><a name="english"></a><a name="chinese"></a><a href="README.zh-CN.md" lang="zh-CN">简体中文</a></p>',
        "",
        '<h1 align="center"><a name="world-models-for-physical-ai"></a><img src=".github/assets/survey-globe.svg" width="34" height="34" align="absmiddle" alt="">&nbsp; Awesome World Models for Physical AI</h1>',
        "",
        '<p align="center"><em>Interfaces, Downstream Uses, and Experimental Evidence</em></p>',
        "",
        '<p align="center">',
        f'  <a href="{SITE_BASE}/assets/survey.pdf"><img src=".github/assets/badges/en-pdf.svg" alt="Paper PDF" height="30"></a>',
        f'  <a href="{SITE_BASE}/"><img src=".github/assets/badges/en-website.svg" alt="Project website" height="30"></a>',
        f'  <a href="{EXPLORER_BASE}"><img src=".github/assets/badges/en-explorer.svg" alt="Evidence Explorer" height="30"></a>',
        f'  <a href="{SITE_BASE}/assets/Evidence-companion.zip"><img src=".github/assets/badges/en-data.svg" alt="Evidence data" height="30"></a>',
        "</p>",
        "",
        f"Source-verified reading list accompanying *World Models for Physical AI: Interfaces, Downstream Uses, and Experimental Evidence*. "
        f"For key findings, interactive figures, RoboTwin/RoboDojo benchmark analyses, and the four controlled open tests, visit the **[Project Website]({SITE_BASE}/)**.",
        "",
        f"**Last Updated:** {last_updated} · **Survey Collection (Frozen):** {total_refs} references ({num_papers} scholarly papers + {num_leaderboards} frozen leaderboards; {num_core} core studies across {num_comparisons} comparisons) · **Recent Papers:** {len(recent_papers)} · [Suggest a paper]({REPO_URL}/issues/new)",
        "",
        f'<p align="center"><a href="{SITE_BASE}/assets/figure-02.pdf"><img src="docs/assets/figure-02.webp" width="900" alt="Research landscape of world models for Physical AI"></a></p>',
        "",
        "**Per-record tags:** `Exec` = task execution outcome · `Comp` = qualifying component test (Table 9) · `Bundled` = specific record excluded in strict sensitivity check. Every core entry links directly to its exact experimental record (`?record=Rxxx`) in the Evidence Explorer.",
        "",
        "## Contents",
        "",
    ]
    if recent_papers:
        lines.append("- [Recent Papers (Post-Survey Updates)](#recent-papers-post-survey-updates)")
    for _, label, _, _ in USE_META:
        lines.append(f"- [{label}](#{slugify(label)})")
    lines.extend([
        f"- [Supporting Literature & Resources ({num_support} References)](#supporting-literature--resources-{num_support}-references)",
        "- [Contributing](#contributing) · [Citation](#citation)",
        "",
    ])

    if recent_papers:
        lines.extend(["## Recent Papers (Post-Survey Updates)", ""])
        for rp in recent_papers:
            name = rp.get("name", "")
            title = rp.get("title", "")
            url = rp.get("url", "")
            venue = rp.get("venue", "")
            year = rp.get("year", "")
            use_tag = rp.get("use", "")
            extras = []
            if rp.get("code"):
                extras.append(f"[Code]({rp['code']})")
            if rp.get("project"):
                extras.append(f"[Project]({rp['project']})")
            head = f"**{name}** — " if name else ""
            title_md = f"[{title}]({url})" if url else title
            extra_str = (" · " + " · ".join(extras)) if extras else ""
            lines.append(f"- {head}{title_md} · {venue} {year} · `{use_tag}`{extra_str}")
    lines.extend([
        "## Survey collection",
        "",
        f"Browse {num_core} studies by use. Select a record number to see the experiment, results and source.",
        "",
    ])

    def resource_links(key: str) -> list[str]:
        r = res_manifest.get(key, {})
        out: list[str] = []
        if r.get("code"):
            out.append(f"[Code]({r['code']})")
        if r.get("project"):
            out.append(f"[Project]({r['project']})")
        return out

    def fmt_record_link(c: dict) -> str:
        rid = c["record_id"]
        url = f"{EXPLORER_BASE}?record={rid}#explorer"
        return f"[{rid}]({url})"

    def fmt_core(key: str, comps: list[dict]) -> str:
        b = bib[key]
        short_name, disp_title = split_method_and_title(key, b["title"], alias_by_key.get(key, ""))
        title_md = f"[{disp_title}]({b['url']})" if b["url"] else disp_title
        head = f"**{short_name}** — " if short_name else ""
        meta = f"{b['venue']} {b['year']}"
        authors = f" · *{b['authors']}*" if b["authors"] else ""

        rec_links = " · ".join(fmt_record_link(c) for c in comps)
        extra_links = resource_links(key)
        extra_str = (" · " + " · ".join(extra_links)) if extra_links else ""
        return f"- {head}{title_md}{authors} · {meta} · {rec_links}{extra_str}"

    def fmt_support(key: str) -> str:
        b = bib[key]
        short_name, disp_title = split_method_and_title(key, b["title"])
        title_md = f"[{disp_title}]({b['url']})" if b["url"] else disp_title
        head = f"**{short_name}** — " if short_name and short_name != disp_title else ""
        authors = f" · *{b['authors']}*" if b["authors"] else ""
        extra_links = resource_links(key)
        extra_str = (" · " + " · ".join(extra_links)) if extra_links else ""
        return f"- {head}{title_md}{authors} · {b['venue']} {b['year']}{extra_str}"

    for use_key, label, sec_ref, guiding_q in USE_META:
        srow = summary_map[use_key]
        c_core = srow["core_papers"]
        stat_line = f"{sec_ref} · {c_core} studies"
        lines.append(f"### {label}")
        lines.append("")
        lines.append(f"> *{guiding_q}*")
        lines.append("")
        lines.append(f"*{stat_line}* · [View experiments →]({EXPLORER_BASE}?use={use_key}#explorer)")
        lines.append("")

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
            lines.append(fmt_core(k, items[k]))
        lines.append("")

    lines.extend([
        "---",
        "",
        f"## Supporting Literature & Resources ({num_support} References)",
        "",
        f"### Surveys & Taxonomies ({len(SURVEY_KEYS)})",
        "",
    ])
    for k in sorted(SURVEY_KEYS, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_support(k))
    lines.append("")

    lines.append(f"### Benchmarks, Datasets & Diagnostics ({len(BENCHMARK_KEYS)})")
    lines.append("")
    for k in sorted(BENCHMARK_KEYS, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_support(k))
    lines.append("")

    lines.append(f"### Foundational & Adjacent World Models / WAMs ({len(additional_wm)})")
    lines.append("")
    for k in sorted(additional_wm, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_support(k))
    lines.append("")

    lines.append(f"### Safety, Failure Recovery & Direct-Policy Controls ({len(SAFETY_CONTROL_KEYS)})")
    lines.append("")
    for k in sorted(SAFETY_CONTROL_KEYS, key=lambda x: (-int(bib[x]["year"]), bib[x]["title"])):
        lines.append(fmt_support(k))
    lines.append("")

    lines.extend([
        "---",
        "",
        "## Contributing",
        "",
        f"[Suggest a paper or correction]({REPO_URL}/issues/new) with a link to the paper, code or project.",
    ])

    OUT_PATH.write_text("\n".join(lines) + "\n", encoding="utf-8")

    # Sanity checks
    covered = core_keys | SURVEY_KEYS | BENCHMARK_KEYS | SAFETY_CONTROL_KEYS | additional_wm
    missing = set(bib.keys()) - covered
    no_url = [k for k, v in bib.items() if not v["url"]]
    record_links = re.findall(r"\?record=(R\d+)", "\n".join(lines))
    print(f"Wrote {OUT_PATH} ({len(lines)} lines)")
    print(f"Total refs: {total_refs} ({num_papers} papers + {num_leaderboards} leaderboards) | Covered: {len(covered)} | Missing: {len(missing)} | Missing URL: {no_url}")
    print(f"Deep-linked Explorer records: {len(record_links)} (unique: {len(set(record_links))})")


if __name__ == "__main__":
    main()
