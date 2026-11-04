#!/usr/bin/env python3
"""Generate docs/mods.md from the jars in mods/.

Reads mcmod.info from every .jar/.zip in mods/ (recursively) and writes a
Markdown table: file, modid, name, version, declared dependencies.
Archives that only contain other jars (Forge cannot load those) are flagged.

Usage: python3 tools/modlist.py [--check]
  --check  exit 1 if docs/mods.md is out of date (for CI)
"""
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
MODS = ROOT / "mods"
OUT = ROOT / "docs" / "mods.md"


def read_info(path: Path):
    try:
        with zipfile.ZipFile(path) as z:
            names = z.namelist()
            has_classes = any(n.endswith(".class") for n in names)
            nested = [n for n in names if n.endswith(".jar")]
            info = []
            if "mcmod.info" in names:
                raw = z.read("mcmod.info").decode("utf-8", "replace")
                try:
                    data = json.loads(raw, strict=False)
                    if isinstance(data, dict):
                        data = data.get("modList") or data.get("modlist") or []
                    info = [m for m in data if isinstance(m, dict)]
                except json.JSONDecodeError:
                    pass
            return info, has_classes, nested
    except zipfile.BadZipFile:
        return [], False, []


def esc(s):
    return str(s).replace("|", "\\|").replace("\n", " ")


def build():
    rows, problems = [], []
    files = sorted(p for p in MODS.rglob("*") if p.suffix in (".jar", ".zip"))
    for p in files:
        rel = p.relative_to(ROOT).as_posix()
        info, has_classes, nested = read_info(p)
        if not has_classes and nested:
            problems.append(f"`{rel}` — архив с вложенными jar ({', '.join(nested)}); Forge его не загрузит")
        if not info:
            rows.append((rel, "—", "—", "—", "нет mcmod.info"))
            continue
        for m in info:
            deps = m.get("dependencies") or m.get("requiredMods") or []
            rows.append((rel, m.get("modid", "?"), m.get("name", "?"),
                         m.get("version", "?"), ", ".join(map(str, deps)) or "—"))

    lines = [
        "# Список модов",
        "",
        "> Файл сгенерирован `python3 tools/modlist.py`. Не редактируйте вручную.",
        "",
        f"Файлов в `mods/`: **{len(files)}**",
        "",
    ]
    if problems:
        lines += ["## ⚠ Проблемы", ""] + [f"- {x}" for x in problems] + [""]
    lines += ["## Моды", "", "| Файл | modid | Название | Версия | Зависимости |",
              "|---|---|---|---|---|"]
    lines += ["| " + " | ".join(esc(c) for c in r) + " |" for r in rows]
    return "\n".join(lines) + "\n"


def main():
    text = build()
    if "--check" in sys.argv:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != text:
            print("docs/mods.md устарел: запустите python3 tools/modlist.py")
            return 1
        return 0
    OUT.write_text(text, encoding="utf-8")
    print(f"Записано: {OUT.relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
