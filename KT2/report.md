KT2 — отчёт: тесты Gilded Rose на C# (xUnit)
============================================

ФИО: <впиши>
Группа: <впиши>

## 1. Среда

- .NET SDK: <заполняется по выводу dotnet --version>
- Тестовый фреймворк: xUnit 2.7.0, Microsoft.NET.Test.Sdk 17.9.0
- Целевой фреймворк: net8.0

## 2. Таблица проверок (13 тестов)

| # | Тест | Вход (Name, SellIn, Quality) | Проверка | Ожидание | Статус (факт) |
|---|------|------------------------------|----------|----------|---------------|
| 1 | NormalBeforeDeadline | Normal Item, 5, 20 | качество -1, срок -1 | (4, 19) | <факт> |
| 2 | NormalAfterDeadline | Normal Item, 0, 20 | качество -2, срок -1 | (-1, 18) | <факт> |
| 3 | NormalQualityNotNegative | Normal Item, 5, 0 | качество не ниже 0 | (4, 0) | <факт> |
| 4 | AgedBrieIncreases | Aged Brie, 5, 20 | качество +1, срок -1 | (4, 21) | <факт> |
| 5 | AgedBrieAfterDeadline | Aged Brie, 0, 20 | качество +2 после дедлайна | (-1, 22) | <факт> |
| 6 | AgedBrieMax50 | Aged Brie, 5, 50 | потолок качества 50 | (4, 50) | <факт> |
| 7 | SulfurasUnchanged | Sulfuras, Hand of Ragnaros, 0, 80 | качество и срок не меняются | (0, 80) | <факт> |
| 8 | BackstageLong | Backstage passes..., 15, 20 | +1 при сроке > 10 | (14, 21) | <факт> |
| 9 | BackstageMedium | Backstage passes..., 10, 20 | +2 при сроке 5..10 | (9, 22) | <факт> |
| 10 | BackstageShort | Backstage passes..., 5, 20 | +3 при сроке 1..5 | (4, 23) | <факт> |
| 11 | BackstageAfterConcert | Backstage passes..., 0, 20 | обнуление после концерта | (-1, 0) | <факт> |
| 12 | ConjuredBeforeDeadline | Conjured Mana Cake, 3, 10 | снижение на 2 | (2, 8) | FAILED (дефект D1) |
| 13 | ConjuredAfterDeadline | Conjured Mana Cake, 0, 10 | снижение на 4 | (-1, 6) | FAILED (дефект D1) |

## 3. Итог прогона

<заполняется по факту: ожидание — Failed: 2, Passed: 11, Total: 13>

## 4. Дефект

D1 — Conjured Mana Cake деградирует как обычный товар:
- до дедлайна качество падает на 1 вместо 2;
- после дедлайна — на 2 вместо 4.
Причина: в UpdateQuality нет ветки для "Conjured".

## 5. Артефакты

- GildedRoseStudentTests.cs — 13 тестов xUnit;
- GildedRose.StudentTests.csproj — проект тестов;
- TestResults/results.trx — TRX-отчёт прогона;
- Коммит: <заполняется по выводу git log -1 --oneline>
