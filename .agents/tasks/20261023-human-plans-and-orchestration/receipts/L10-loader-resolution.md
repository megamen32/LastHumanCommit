# L10 — разрешение выбора установленного LHC loader

Дата: 2026-10-23 (Europe/Moscow)

## Результат

В текущем пользовательском профиле Codex включён только целевой LHC из зарегистрированного Git marketplace `megamen32-plugins`, версия `1.5.38`. Устаревшая запись `last-human-commit@fleet-lhc` версии `1.5.36` осталась установленной для обратимости, но выключена штатным Plugins browser. В активных старых сессиях плагины не перезагружались.

## Сверка до переключения

До действия свежий `codex plugin list --json` показывал обе точные записи установленными и включёнными. Идентификаторы и версии были подтверждены JSON, а не сокращёнными названиями строк TUI:

| pluginId | version | installed | enabled | установленный cache root |
|---|---:|---:|---:|---|
| `last-human-commit@megamen32-plugins` | `1.5.38` | `true` | `true` | `/home/roomhacker/.codex/plugins/cache/megamen32-plugins/last-human-commit/1.5.38` |
| `last-human-commit@fleet-lhc` | `1.5.36` | `true` | `true` | `/home/roomhacker/.codex/plugins/cache/fleet-lhc/last-human-commit/1.5.36` |

У обеих установок один plugin name и параллельные native Codex entrypoints, включая hooks и skill `last-human-commit`; при одновременном включении выбор LHC loader не был однозначным. Это отдельные marketplace-записи, а не одна и та же версия.

## Действие и проверка после

В `codex` → `/plugins` → Installed выбран ряд `Last Human Commit · Fleet LHC`; его detail view подтвердил marketplace `fleet-lhc` и версию `1.5.36`. Нажат Space на выбранном ряду отключил только эту запись. В предыдущей попытке Space при активном поисковом поле ничего не изменил; это было обнаружено readback и не засчитано как переключение. Настройки вручную не редактировались, запись не удалялась, cache не очищался.

Свежий readback: `codex plugin list --json`, раздел `installed`, отфильтрованный по точным `pluginId`:

| pluginId | version | installed | enabled | marketplace/source |
|---|---:|---:|---:|---|
| `last-human-commit@megamen32-plugins` | `1.5.38` | `true` | `true` | Git `https://github.com/megamen32/LastHumanCommit.git`; plugin source `/home/roomhacker/.codex/.tmp/marketplaces/megamen32-plugins/plugins/last-human-commit/native/codex` |
| `last-human-commit@fleet-lhc` | `1.5.36` | `true` | `false` | local marketplace `/home/roomhacker/.local/share/agent-harness-fleet/plugin-rollout/marketplaces/codex-fleet-lhc`; plugin source `/home/roomhacker/.local/share/agent-harness-fleet/plugin-rollout/marketplaces/codex-fleet-lhc/versions/06ae0e1405d333fb9408b1838c31327bfa2cc4058122f4b15867b0d40e65958a/last-human-commit/native/codex` |

Сохранённое состояние `~/.codex/config.toml`, прочитанное после действия:

```toml
[plugins."last-human-commit@fleet-lhc"]
enabled = false

[plugins."last-human-commit@megamen32-plugins"]
enabled = true
```

Codex CLI: `codex-cli 0.162.1`. Проверялась структура штатного `codex plugin` CLI (`add`, `list`, `marketplace`); для обратимого enable/disable использован Plugins browser, не удаление и не прямое редактирование конфигурации. Официальное описание Codex plugin management: [OpenAI Developers — Package your plugin](https://developers.openai.com/plugins/build/plugins).

## Точный установленный entrypoint и хеши

Выбранная включённая установка: `/home/roomhacker/.codex/plugins/cache/megamen32-plugins/last-human-commit/1.5.38`.

| Файл | SHA-256 | подтверждённая версия |
|---|---|---|
| `.codex-plugin/plugin.json` | `bfb160848184745a839e54b81eb0fc236679ce2699e679dd9b229d5e112a3f84` | manifest `1.5.38` |
| `skills/last-human-commit/SKILL.md` | `cefec29c9023a8dc1dd51dc8cb1536f187cab038d7c1cf5b992ae0148c7a09ff` | находится в cache `1.5.38` |

Для точного различения старой записи проверен её установленный cache:

| Файл | SHA-256 | версия |
|---|---|---|
| `/home/roomhacker/.codex/plugins/cache/fleet-lhc/last-human-commit/1.5.36/.codex-plugin/plugin.json` | `aef350b8708481dfad9b5527c3171c506330bb1a008f57bfee0bedbe1ab2ce9d` | manifest `1.5.36`, disabled |
| `/home/roomhacker/.codex/plugins/cache/fleet-lhc/last-human-commit/1.5.36/skills/last-human-commit/SKILL.md` | `afad52e85cdca8beab99f457dca8838c708f0a417ce1c7ec7dbe4c5be662e3a2` | находится в cache `1.5.36`, disabled |

## Откат и запуск свежего consumer

Откат: открыть `codex` → `/plugins` → Installed, выбрать точную запись `Last Human Commit · Fleet LHC` с `pluginId=last-human-commit@fleet-lhc`, `version=1.5.36`, нажать Space для включения. Проверить результат через `codex plugin list --json`. Запись 1.5.38 при этом не переключать.

Чтобы получить consumer с выбранным loader: из каталога реального consumer-проекта (не checkout LastHumanCommit) запустить `codex` и начать новый чат/сессию. Он автоматически использует включённый `last-human-commit@megamen32-plugins` `1.5.38`. Не использовать `codex resume` для этой проверки: существующая сессия не перезагрузила plugins/hooks. Эта сессия и прежние остановленные tester sessions не считаются свежей consumer-проверкой.

На текущем шаге не запускались consumer tests, не менялись task plan/artifacts кроме этого receipt, не изменялись source/package файлы и не создавался commit.
