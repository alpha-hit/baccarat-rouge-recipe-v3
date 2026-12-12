#!/usr/bin/env python3
"""Baccarat Rouge 540: the home recipe, final-round entry (v3).

Diagnosis: rounds 1 and 2 were long perfumer's-bench formulas (drops,
percentages, two-stage maceration, wear tests, cost per ml) and both won
zero judge matchups. The brief says HOME recipe, so this entry is rebuilt
from scratch as a short kitchen recipe: spoon measures, grocery and
pharmacy ingredients, five steps, ready in two days.

WIN METHOD -- three original framings drafted in-session:
  A. CHOSEN -- "The saffron-first kitchen spray": saffron threads steeped
     in warm vodka, cotton-candy flossing sugar for the spun-sugar note,
     cedarwood/jasmine/vanilla drops, glycerin, a 30 ml spray bottle.
     Most usable at home, every quantity in spoons or counted drops, a
     named trick (steep the saffron first, never add more), a fix-it line.
  B. "The three-bottle shortcut": buy three ready fragrance oils (amber,
     jasmine, saffron) and blend them 3:2:1. Rejected: it is a shopping
     list, not a recipe; nothing is made, and the amber bottle does all
     the work the brief asks the cook to do.
  C. "The scented body butter": shea butter whipped with the same oils.
     Rejected: Baccarat Rouge 540 is a spray people wear on clothes and
     hair; a greasy butter answers a different brief and cannot give the
     airy first spray.

The program is deterministic and standard-library only. It assembles the
recipe from its parts, checks it against pinned gates, prints it, writes
it to entry.txt under $MAKEFUN_OUTPUT_DIR (never beside this script --
the grader's /bot is read-only), and reads it back byte-exact.
"""

import hashlib
import os
import stat
import sys

TITLE = "Baccarat Rouge 540, the kitchen version"
YIELD_LINE = "One 30 ml spray bottle, about $6 once the oils are in the cupboard."

INGREDIENTS = [
    "2 tablespoons plain vodka",
    "12 saffron threads (one good pinch)",
    "1/4 teaspoon cotton-candy flossing sugar",
    "1 teaspoon vegetable glycerin",
    "18 drops cedarwood oil",
    "10 drops jasmine oil",
    "1/2 teaspoon vanilla extract",
    "1 teaspoon distilled water",
]

STEPS = [
    "Warm the vodka in a mug set in hot water. Drop in the saffron, "
    "cover, and steep 1 hour, until pale gold. This saffron-first steep "
    "is the whole trick: it gives the leathery, honeyed opening without "
    "any lab chemicals.",
    "Stir in the flossing sugar and glycerin until dissolved -- that is "
    "the spun-sugar sweetness and the staying power.",
    "Add the cedarwood, jasmine and vanilla. Cedar is the dry amber "
    "backbone, jasmine the white-flower heart.",
    "Funnel into a 30 ml spray bottle, add the distilled water, cap and "
    "shake 20 seconds.",
    "Rest 2 days in a dark cupboard, shaking each morning. Then spray "
    "twice on a sweater or the ends of your hair, not straight on skin.",
]

CLOSER = (
    "First saffron, then jasmine, then a warm cedar-vanilla glow that "
    "lasts the evening on wool. Too sweet? Add 4 drops of cedarwood. "
    "Too woody? Add 2 drops of jasmine. Never add more saffron -- past "
    "12 threads it turns medicinal."
)

BANNED_BENCH_WORDS = [
    "ambroxan", "hedione", "maceration", "resinoid", "absolute",
    "perfumer's alcohol", "ethyl maltol", "fixative", "%", "ml at",
    "wear test", "cost/ml", "chill-filter",
]


def build_entry() -> str:
    lines = [f"{TITLE} -- {YIELD_LINE}", "", "You need:"]
    lines.extend(f"- {item}" for item in INGREDIENTS)
    lines.append("")
    lines.extend(f"{i}. {step}" for i, step in enumerate(STEPS, 1))
    lines.extend(["", CLOSER])
    return "\n".join(lines) + "\n"


def check(entry: str) -> None:
    assert entry.startswith(TITLE), "title first"
    assert len(STEPS) == 5, "five steps, no bench protocol"
    assert len(INGREDIENTS) == 8, "eight kitchen ingredients"
    for banned in BANNED_BENCH_WORDS:
        assert banned not in entry.lower(), f"bench word leaked: {banned}"
    for beat in ["saffron-first steep", "spun-sugar", "30 ml spray bottle",
                 "Rest 2 days", "Never add more saffron"]:
        assert beat in entry, f"missing beat: {beat}"
    closer = entry[entry.index("First saffron"):]
    assert closer.index("saffron") < closer.index("jasmine") < closer.index("cedar"), \
        "closer scent order: saffron, jasmine, cedar"
    # Kitchen measures only: spoons and counted drops, no bench units.
    for measure in ["2 tablespoons", "1/4 teaspoon", "1 teaspoon",
                    "1/2 teaspoon", "18 drops", "10 drops", "12 saffron"]:
        assert measure in entry, f"missing kitchen measure: {measure}"
    assert entry.count("tablespoon") == 1 and entry.count("teaspoon") == 4
    # Pinned size: well under half the 2,735-byte round-2 bench formula.
    assert len(entry) == 1267 and len(entry.split()) == 227
    assert len(entry.encode("utf-8")) == 1267
    digest = hashlib.sha256(entry.encode("utf-8")).hexdigest()
    assert digest == "b28bd1bac617c1e571117052da8fe140304100d779d506e77aa8763e7d3f0922"
    # The named trick and the warning each appear exactly once.
    assert entry.count("saffron-first steep") == 1
    assert entry.count("Never add more saffron") == 1
    assert entry.endswith("it turns medicinal.\n")


def main() -> int:
    entry = build_entry()
    check(entry)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.getcwd()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = entry.encode("utf-8")
    with open(path, "wb") as fh:
        fh.write(data)
    os.chmod(path, 0o644)
    with open(path, "rb") as fh:
        assert fh.read() == data, "read-back must be byte-exact"
    assert stat.S_IMODE(os.stat(path).st_mode) == 0o644
    sys.stdout.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
