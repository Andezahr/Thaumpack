# Известные проблемы

Формат: `KI-NNN` — статус — описание. При закрытии укажите коммит/версию.

## Открытые

### KI-001 — открыто — Удар по овце пустой рукой
- **Симптом:** проблема (вероятно, краш) при ударе овцы без предмета в руке.
- **Гипотеза:** NullPointerException в обработчике `LivingAttackEvent`/`LivingHurtEvent` одного из аддонов (не проверяется пустая рука). Подозреваемые: Thaumic Horizons 1.8.10, WarpTheory 1.0f-DEV, Tainted Magic, Forbidden Magic.
- **Нужно:** `crash-reports/crash-*.txt` или `logs/fml-client-latest.log` — в стектрейсе будет класс виновника.

### KI-002 — открыто — Ruins и Treasure не загружаются
- `mods/Ruins-1.7.10.zip` и `mods/Treasure_3.0.8_mc1.7.10.zip` — архивы с jar внутри, Forge их не видит.
- **Решение:** распаковать (см. ROADMAP, Этап 1).

### KI-003 — открыто — Дубль Thaumic Expanse
- `mods/Thaumic Expanse.zip` содержит три старые версии; актуальная `ThaumicExpanse-1.7.10-1.1.1.jar` уже лежит отдельно.
- **Решение:** удалить архив.

### KI-004 — открыто — Низкие ID зелий WitchingGadgets
- 33–35 (`config/WitchingGadgets.cfg`) — рядом с ванильными; риск пересечения с модами, назначающими ID автоматически.
- **Решение:** перенести в 100+. Проверка: `python3 tools/check_ids.py --check`.

### KI-005 — открыто — Конфиги отсутствующих модов
- `InfernalMobs.cfg`, `Waila.cfg`, `FpsReducer/`, `ChunkAnimator.cfg`, `baublelicious.cfg`.

### KI-006 — открыто — DEV-сборка WarpTheory
- `WarpTheory-1.7.10-1.0f-DEV.jar` — не релиз.

## Закрытые
_пока нет_
