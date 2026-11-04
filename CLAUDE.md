# Thaumpack — заметки для работы над сборкой

Сборка Minecraft **1.7.10 / Forge** с упором на аддоны **Thaumcraft 4**.

## Структура
- `mods/` — jar-файлы модов (`mods/1.7.10/` — библиотеки: Baubles, CodeChickenLib, bspkrsCore)
- `config/` — конфиги модов
- `resourcepacks/` — ресурспаки
- `docs/` — документация (`mods.md` и `ids.md` генерируются скриптами)
- `tools/` — скрипты Python 3 без внешних зависимостей

## Правила
- Решения о модах — по `docs/mod-policy.md`; план — `ROADMAP.md`.
- После изменения `mods/` или `config/` запускать:
  - `python3 tools/modlist.py`
  - `python3 tools/check_ids.py`
- Каждое изменение — запись в `CHANGELOG.md` (раздел Unreleased).
- Найденные проблемы — в `docs/known-issues.md` с номером `KI-NNN`.
- Не изменять jar-файлы внутри; замена мода = удаление старого файла + добавление нового.
