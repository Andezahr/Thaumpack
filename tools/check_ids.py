#!/usr/bin/env python3
"""Collect potion / enchantment / biome / dimension IDs from config/ and
report conflicts. Writes docs/ids.md.

Forge 1.7.10 configs are scanned with simple heuristics on the key name, so
review the generated table — new mods may need a rule added to CATEGORIES.

Usage: python3 tools/check_ids.py [--check]
  --check  exit 1 on any ID conflict or unsafe potion ID (for CI)
"""
import re
import sys
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CONFIG = ROOT / "config"
OUT = ROOT / "docs" / "ids.md"

LINE = re.compile(r'^\s*I:"?([^"=]+?)"?\s*=\s*(-?\d+)\s*$')
CATEGORY_HINT = re.compile(r'^\s*([\w" .-]+?)\s*\{\s*$')

# category -> (key regex, section regex). Matching is case-insensitive.
# Order matters: the first match wins ("biome.id.EnchantedForest" is a biome).
CATEGORIES = {
    "biome": (r"biome(?!.*(weight|spread|chance))", None),
    "dimension": (r"(dim|dimension)(?!.*(density|provider))", None),
    "potion": (r"potion", None),
    "enchantment": (r"enchant|^ench_|id_enchant", r"enchant"),
}
# Keys that look like IDs but are not (UI slots, config values, etc.)
IGNORE = re.compile(r"gui\.|density|weight|chance|rarity|level|cost|max|min|"
                    r"radius|range|tick|time|amount|size|rate|spawn", re.I)
# Vanilla dimensions are expected to repeat (e.g. ThaumicTinkerer refers to them).
VANILLA_DIMS = {-1, 0, 1}
# Vanilla 1.7.10 potions occupy 1..23; 24..31 are commonly taken by other mods,
# and auto-assigning mods (Thaumcraft etc.) grab the first free slots after that.
POTION_SAFE_MIN = 40


def classify(key, section):
    if IGNORE.search(key):
        return None
    for cat, (key_re, sec_re) in CATEGORIES.items():
        if re.search(key_re, key, re.I) or (sec_re and section and re.search(sec_re, section, re.I)
                                            and re.search(r"id$|^id", key, re.I)):
            return cat
    return None


def scan():
    found = []  # (cat, id, file, key)
    for path in sorted(CONFIG.rglob("*.cfg")):
        section = None
        for raw in path.read_text(encoding="utf-8", errors="replace").splitlines():
            h = CATEGORY_HINT.match(raw)
            if h:
                section = h.group(1).strip('" ')
                continue
            m = LINE.match(raw)
            if not m:
                continue
            key, value = m.group(1).strip(), int(m.group(2))
            cat = classify(key, section)
            if cat is None or value == -1:  # -1 = auto/disabled in most mods
                continue
            found.append((cat, value, path.relative_to(ROOT).as_posix(), key))
    return found


def main():
    found = scan()
    by = defaultdict(list)
    for cat, value, f, key in found:
        by[(cat, value)].append((f, key))

    conflicts = []
    for (cat, value), owners in sorted(by.items()):
        files = {f for f, _ in owners}
        if len(files) > 1 and not (cat == "dimension" and value in VANILLA_DIMS):
            conflicts.append((cat, value, owners))
    unsafe = [(v, f, k) for c, v, f, k in found if c == "potion" and v < POTION_SAFE_MIN]

    lines = ["# Таблица ID", "",
             "> Сгенерировано `python3 tools/check_ids.py`. Перед добавлением мода сверяйтесь с этой таблицей.",
             "> Значение `-1` (авто) в таблицу не попадает.", ""]
    lines += ["## ⚠ Конфликты", ""]
    lines += ([f"- **{c} {v}**: " + "; ".join(f"`{f}` → `{k}`" for f, k in o) for c, v, o in conflicts]
              or ["Нет."])
    lines += ["", f"## ⚠ Зелья с ID < {POTION_SAFE_MIN}", "",
              "Ванильные зелья занимают 1–23, а моды с автоназначением (Thaumcraft и др.) берут первые свободные слоты.", ""]
    lines += [f"- `{f}` → `{k}` = {v}" for v, f, k in unsafe] or ["Нет."]
    for cat in CATEGORIES:
        rows = sorted((v, f, k) for c, v, f, k in found if c == cat)
        lines += ["", f"## {cat}", "", "| ID | Конфиг | Ключ |", "|---:|---|---|"]
        lines += [f"| {v} | `{f}` | `{k}` |" for v, f, k in rows] or ["| — | — | — |"]
    text = "\n".join(lines) + "\n"

    if "--check" in sys.argv:
        for c, v, o in conflicts:
            print(f"CONFLICT {c} {v}: {o}")
        for v, f, k in unsafe:
            print(f"UNSAFE potion id {v}: {f} {k}")
        return 1 if conflicts or unsafe else 0
    OUT.write_text(text, encoding="utf-8")
    print(f"Записано: {OUT.relative_to(ROOT)} (конфликтов: {len(conflicts)}, опасных зелий: {len(unsafe)})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
