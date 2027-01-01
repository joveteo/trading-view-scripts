#!/usr/bin/env python3
"""Check what can be checked without TradingView, which alone can compile Pine.

Pine scripts cannot share code without publishing a library, so some calculations are copied between scripts. This compares
the copies, after undoing the different names, so that a fix in one cannot miss the other. It also checks links and counts.
"""
import pathlib
import re
import sys
import urllib.parse

ROOT = pathlib.Path(__file__).resolve().parents[1]
STAGE, TREND = "Weinstein Stage Analysis/weinstein-stage-analysis", "custom/Custom Supertrend/custom-supertrend"
WEIS, CUSTOM, VIXFIX = ("Weis Wyckoff Method/weis-wyckoff-method", "custom/Custom VixFix/custom-vixfix",
                        "Larry Williams VixFix/larry-williams-vixfix")
# (what, script and its first and last line, the copy and its first and last line, names in the copy -> names in the first)
COPIES = [
    ("Weinstein moving average", STAGE, r"^maValue\(", r"^        => ", TREND, r"^maValue\(", r"^        => ",
     {"string maType": "string type", "float maSource": "float src", "switch maType": "switch type", "maSource": "src"}),
    ("Weinstein stages", STAGE, r"^calcWeinstein\(\)", r"^\[stageMa, stageId\]", TREND, r"^calcWeinstein\(\)", r"lookahead=",
     {"stageMaType": "maType", "stageMaLength": "maLength", "stageBandPct": "withinRangePercent", "stageTimeframe": "htf"}),
    ("Weis waves", WEIS, r"^bool useClose", r"^float res ", CUSTOM, r"^bool useClose", r"^float res ", {}),
    ("Weis Value input", WEIS, r"^float methodvalue", r"^float methodvalue", CUSTOM, r"^float methodvalue", r"^float methodvalue",
     {"Weis Method": "Method"}),
    ("VixFix buy lines", VIXFIX, r"^buy1", r"^buy3", CUSTOM, r"^buy1", r"^buy3", {}),
]


def block(path, first, last):
    """The lines from the first match to the last, without comments and spacing."""
    lines = (ROOT / path).read_text().splitlines()
    start = next(i for i, line in enumerate(lines) if re.search(first, line))
    end = next(i for i in range(start, len(lines)) if re.search(last, lines[i]))
    return re.sub(r"\s+", "", "\n".join(line.split("//")[0] for line in lines[start:end + 1]))


def problems():
    for what, one, first1, last1, two, first2, last2, names in COPIES:
        copy = block(two, first2, last2)
        for theirs, ours in names.items():
            copy = copy.replace(re.sub(r"\s+", "", theirs), re.sub(r"\s+", "", ours))
        if block(one, first1, last1) != copy:
            yield f"{what}: {two} differs from {one}"
    for readme in ROOT.rglob("*.md"):
        for link in re.findall(r"\]\((?!https?:|#)([^)#]+)", readme.read_text()):
            if not (readme.parent / urllib.parse.unquote(link)).exists():
                yield f"{readme.relative_to(ROOT)}: broken link {link}"
    for path in {STAGE, TREND, WEIS, CUSTOM, VIXFIX, "custom/Custom Orb/custom-orb", "All Moving Averages/all-moving-averages"}:
        text = (ROOT / path).read_text()
        if "//@version=6" not in text or urllib.parse.quote(path) not in text:
            yield f"{path}: no version or wrong Source line"
        # A future value may be read only with an offset or an explicit check of the time it was known.
        if "lookahead_on" in text and "[1]" not in text.split("lookahead_on")[0]:
            yield f"{path}: lookahead_on without an offset"
    averages = (ROOT / "All Moving Averages/all-moving-averages").read_text()
    kinds = len(set(re.findall(r"^(\w+)Length\d = input", averages, re.M)))
    rows = len(re.findall(r"^\| [A-Z]+ \|", (ROOT / "All Moving Averages/README.md").read_text(), re.M))
    word = {12: "twelve", 13: "thirteen", 14: "fourteen"}.get(kinds, "?")
    for readme in ("README.md", "All Moving Averages/README.md"):
        if word not in (ROOT / readme).read_text() or rows != kinds:
            yield f"{readme}: there are {kinds} moving averages"


if __name__ == "__main__":
    found = list(problems())
    print("\n".join(found) or "All copies match, all links work.")
    sys.exit(1 if found else 0)
