# Дорожная карта Thaumpack

Цель сборки: **как можно больше аддонов Thaumcraft 4 при минимуме изменений вне Thaumcraft**
(см. [docs/mod-policy.md](docs/mod-policy.md)).

Отмечайте выполненные пункты `[x]` и записывайте изменения в [CHANGELOG.md](CHANGELOG.md).

---

## Этап 0 — Инфраструктура
- [x] `.gitignore` для локальных файлов игры (saves, logs, crash-reports, options.txt…)
- [x] Генератор списка модов: `tools/modlist.py` → [docs/mods.md](docs/mods.md)
- [x] Проверка ID: `tools/check_ids.py` → [docs/ids.md](docs/ids.md)
- [x] Журнал проблем: [docs/known-issues.md](docs/known-issues.md)
- [ ] Определиться с Java-стеком (Этап 2) и зафиксировать версию Forge (минимум **10.13.4.1614** — её требует JourneyMap 5.2.3)
- [ ] Инстанс Prism Launcher / MultiMC (`instance.cfg`, `mmc-pack.json`)
- [ ] Перейти от хранения `.jar` в git к манифесту (**packwiz**: ссылки на CurseForge/Modrinth + хеши)
- [ ] README: требования, установка, параметры JVM
- [ ] Версионирование: git-теги + GitHub Releases

## Этап 1 — Стабильность
- [ ] Распаковать `mods/Ruins-1.7.10.zip` (jar + `resources/ruins` → `mods/resources/`)
- [ ] Распаковать `mods/Treasure_3.0.8_mc1.7.10.zip` (jar в `mods/`)
- [ ] Удалить `mods/Thaumic Expanse.zip` (дубль, внутри старые версии)
- [ ] Удалить конфиги отсутствующих модов: `InfernalMobs.cfg`, `FpsReducer/`, `ChunkAnimator.cfg`, `baublelicious.cfg` (`Waila.cfg` — оставить, если вернём Waila)
- [ ] Перенести ID зелий WitchingGadgets (33–35) в 100+
- [ ] Разобрать краш «удар по овце рукой» (нужен crash-report) — KI-001
- [ ] WarpTheory: заменить DEV-сборку на релиз / форк GTNH
- [ ] Заменить заброшенные версии на форки GTNH (проверять каждую на совместимость с выбранным стеком):
  - [ ] Thaumic Horizons
  - [ ] Automagy
  - [ ] Thaumic Tinkerer
  - [ ] Thaumic Bases
  - [ ] Witching Gadgets
  - [ ] Tainted Magic
  - [ ] Forbidden Magic
  - [ ] Thaumic Exploration
  - [ ] Gadomancy
  - [ ] Thaumcraft NEI Plugin / NotEnoughItems
  - [ ] Magic Bees / Forestry
- [ ] Чистый тест: новый мир, вход во все измерения (Outer Lands, Twilight, Bedrock TT, Outer Gadomancy), лог без исключений

## Этап 2 — Производительность и клиент
Выбрать **одну** ветку:
- [ ] **A (классика):** Java 8 + OptiFine E7 + FastCraft, `-Xmx4G -XX:+UseG1GC`
- [ ] **B (рекомендуется):** lwjgl3ify (Java 17–21) + Angelica + Hodgepodge + ArchaicFix (+ UniMixins, GTNHLib, FalsePatternLib)

Далее:
- [ ] Waila (или версия GTNH) + плагины для Thaumcraft
- [ ] Проверить русификацию аддонов, оставить ClientFixer (русские шрифты)

## Этап 3 — Больше аддонов Thaumcraft
Перед добавлением: проверить существование версии для 1.7.10, зависимости, сверить [docs/ids.md](docs/ids.md).
- [ ] Salis Arcana (GTNH)
- [ ] Thaumcraft Research Tweaks (GTNH)
- [ ] Thaumic Boots
- [ ] Thaumic Insurgence *(проверить)*
- [ ] Thaumic Concilium *(проверить)*
- [ ] Опциональные «TC+» (тянут чужую механику — решить по [политике](docs/mod-policy.md)):
  Thaumic Energistics (AE2), Electro-Magic Tools (IC2), Blood Arsenal (Blood Magic)
- [ ] Проверить, что мелкие уже установленные аддоны работают без ошибок: Thaumic Utilities, Thaumic Errata, Thaumic Alchemy, NodalMechanics, alchgrate

## Этап 4 — Баланс и связность
- [ ] MineTweaker 3 + ModTweaker: убрать дубли (фокусы, ремонт), перевести чужие рецепты на аркановые
- [ ] Решить, сколько варпа допустимо (WarpTheory + Tainted Magic + Forbidden Magic)
- [ ] Упорядочить вкладки исследований аддонов в Thauminomicon
- [ ] (опц.) Квесты BetterQuesting: от первого жезла до Outer Lands

## Этап 5 — Сервер и автоматизация
- [ ] Серверный профиль без клиентских модов (OptiFine/Angelica, JourneyMap, Dynamic Surroundings, SoundFilters, InvTweaks, MouseTweaks, clientfixer)
- [ ] GitHub Actions: `tools/check_ids.py --check`, `tools/modlist.py --check`
- [ ] GitHub Actions: headless-запуск сервера → генерация мира → проверка лога на исключения
- [ ] Экспорт `.mrpack` / CurseForge zip в Releases

## Этап 6 — Полировка
- [ ] Один основной ресурспак (сейчас их 4)
- [ ] Главное меню / загрузочный экран, иконка сборки
- [ ] Гайд по сборке
