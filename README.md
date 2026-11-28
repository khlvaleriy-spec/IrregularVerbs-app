# Три формы

Игра для Android, в которой взрослый русскоязычный человек учит три формы английских неправильных глаголов (V1, V2, V3) по 5–10 минут в день.

- Основной набор: 133 самых частых глагола, по 3 живых примера с переводом на каждый.
- Карта: 4 линии по схемам форм (cut–cut–cut, buy–bought–bought, come–came–come, go–went–gone), уровни по 6–8 глаголов.
- Повторение по системе Лейтнера: 5 ящиков, интервалы 1, 2, 4, 8 и 16 дней.
- Язык — британский английский: формы, написание, озвучка en-GB. Американские варианты не убраны: формы (gotten, fit, dove), слова в примерах (flat — apartment) и написание (kilometre — kilometer) помечены «США» и объяснены. Американская форма засчитывается, но игра показывает британскую.

## Стек

React Native + Expo (TypeScript), Expo Router, Jest + React Native Testing Library, ESLint. Дальше по плану: SQLite (expo-sqlite + Drizzle) для прогресса, Zustand, Reanimated, уведомления, EAS Build для Google Play.

## Как запустить

```bash
npm ci
npm start          # Expo Go на телефоне: отсканировать QR-код
npm run check      # типы, линтер и тесты, то же делает CI
```

## Где что лежит

| Путь | Что там |
| --- | --- |
| `src/app/` | Экраны (Expo Router): карта, повторение, словарь |
| `src/domain/` | Логика без интерфейса: глаголы и уровни, проверка ответа, ящики Лейтнера |
| `src/data/verbs.json` | Словарь: 291 глагол (core / extra / rare), примеры, американские варианты |
| `src/__tests__/` | Тесты логики, целостности данных и экрана словаря |
| `data-tools/` | Скрипты, которыми собран словарь из PDF-таблицы, и таблица `verbs.csv` для просмотра в Excel |
| `prototype/index.html` | Кликабельный прототип в одном файле, открывается в браузере |

## Формат глагола

```json
{
  "base": "get", "past": ["got"], "participle": ["got"],
  "ru": "получать, становиться", "group": "ABB", "tier": "core",
  "us": { "participle": ["gotten"] },
  "usNote": "В Британии V3 — got … В США gotten …",
  "usExample": { "en": "We have gotten lost again.", "ru": "Мы опять заблудились." },
  "examples": [{ "en": "…", "ru": "…", "form": "past", "topic": "техника", "ukus": [{ "uk": "flat", "us": "apartment", "ru": "квартира" }] }]
}
```

`past` и `participle` — британские формы, засчитываются все. `us` — американские формы: засчитываются с пометкой «США».

## Пересборка словаря

```bash
python3 -I data-tools/americanisms.py src/data   # пометки «США»; список слов — data-tools/uk_us_words.json
python3 -I data-tools/to_csv.py src/data && mv src/data/verbs.csv data-tools/
```

Скрипты читают `verbs.json` и `uk_us_words.json` из указанной папки: перед запуском `americanisms.py` скопируйте `data-tools/uk_us_words.json` в `src/data/`.
