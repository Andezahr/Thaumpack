# Политика включения модов

**Главный принцип:** как можно больше аддонов Thaumcraft 4, как можно меньше изменений вне Thaumcraft.

## Категории

| Категория | Правило | Примеры |
|---|---|---|
| **Core** | Thaumcraft и его аддоны — берём всё рабочее | Thaumcraft, Thaumic Tinkerer, Automagy, Gadomancy… |
| **Dependency** | Библиотеки и моды, без которых не работает аддон | Baubles, Travellers Gear, DummyCore, CodeChicken*, Mantle |
| **Integration** | Чужой мод, у которого с TC есть глубокая интеграция | Forestry + Magic Bees |
| **TC+** | Аддон TC, тянущий крупный чужой мод. Только по отдельному решению | Thaumic Energistics (AE2), EMT (IC2) |
| **Client** | Не меняют геймплей — допустимы | JourneyMap, InvTweaks, MouseTweaks, Dynamic Surroundings, SoundFilters, NEI |
| **Performance** | Оптимизация и исправления — допустимы | OptiFine/Angelica, Hodgepodge, FastCraft |
| **Off-topic** | Меняют геймплей без связи с TC — по умолчанию **нет** | — |

## Требуют решения (сейчас в сборке)
| Мод | Категория | Предложение |
|---|---|---|
| TConstruct + Mantle | Off-topic | убрать, если нет аддонов TC, которым он нужен |
| Botania | Integration? | решить: интеграция есть, но это отдельная большая система магии |
| Twilight Forest | Off-topic | решить |
| Iron Chest | Off-topic (QoL) | можно оставить |
| Backpack, MoreFurnaces, Treecapitator | Off-topic (QoL) | решить |
| CraftableAnimals | Off-topic | убрать |
| Ruins, Treasure | Off-topic (worldgen) | решить (сейчас всё равно не загружаются) |

## Чеклист добавления мода
1. Есть версия для 1.7.10; предпочтение — поддерживаемым форкам (GTNH).
2. Все зависимости известны и есть в сборке.
3. Запуск без исключений в `logs/fml-client-latest.log`.
4. `python3 tools/check_ids.py` — без конфликтов (после первого запуска с новым модом в `config/` появится его конфиг).
5. `python3 tools/modlist.py` — обновить `docs/mods.md`.
6. Запись в `CHANGELOG.md`.
