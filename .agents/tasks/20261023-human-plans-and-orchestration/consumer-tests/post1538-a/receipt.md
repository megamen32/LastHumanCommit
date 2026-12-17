# Квитанция независимой проверки установленного LHC

Дата: 2026-10-23 (Europe/Moscow)
Статус: BLOCKED до consumer-сценария; остановлено по условию поручения.

## Цель и результат

Требовалось провести потребительскую проверку установленного `last-human-commit@megamen32-plugins` версии 1.5.38: делегировать одному Writer русскую инструкцию объёмом около 600–900 слов, затем открыть реальный локальный `plan.html` и проверить показанный прогресс и прогноз завершённого плана при остатке 0.

## Проверка обязательного gate

- `codex plugin list` показывает `last-human-commit@megamen32-plugins` **installed, enabled, 1.5.38**, источник: `/home/roomhacker/.codex/.tmp/marketplaces/megamen32-plugins/plugins/last-human-commit/native/codex`.
- Тот же список одновременно показывает `last-human-commit@fleet-lhc` **installed, enabled, 1.5.36**, источник: `/home/roomhacker/.local/share/agent-harness-fleet/plugin-rollout/marketplaces/codex-fleet-lhc/versions/06ae0e1405d333fb9408b1838c31327bfa2cc4058122f4b15867b0d40e65958a/last-human-commit/native/codex`.
- Это доказывает наличие и включённость двух установок, но не определяет, какая из них реально повлияла на текущую Codex-сессию. Переменные `CODEX`, `LHC`, `PLUGIN`, `AGENT_HERDER`, `MCP` в её окружении не вывели идентификатор активной версии. Runtime-маркер выбранного плагина не установлен.
- Решение: требуемую загрузку именно 1.5.38 доказать не удалось; условие остановки выполнено. 1.5.36 не менялась.

## Границы и следы

- Рабочая папка: `/home/roomhacker/agents-projects/LastHumanCommit`.
- Разрешённая папка квитанции: `.agents/tasks/20261023-human-plans-and-orchestration/consumer-tests/post1538-a/`.
- Указанная папка и родительский каталог задачи отсутствовали до записи этой квитанции.
- Исходник плагина не читался и не изменялся. Writer не запускался; `plan.html` не открывался; acceptance-прогресс и прогноз не наблюдались.
- SHA кода/сборки не снят: активный артефакт сессии не удалось однозначно идентифицировать. SHA не следует выводить из пути установленной версии.
- Текущая сессия по Agent Herder: Codex, `gpt-6-luna`, ID `01a16606-610b-7df0-a862-99a61d0f43b3`, хост `roomhacker-server-100`.
- Лимиты модели/provider для предполагаемого Writer не запрашивались: dispatch не выполнялся после отказа обязательного gate. Фактические параметры выполнения и браузера не наблюдались.

## Следующий шаг

Сначала получить runtime-доказательство, однозначно связывающее текущий Codex turn с `last-human-commit@megamen32-plugins` версии 1.5.38. До этого не запускать Writer или browser acceptance и не менять старый плагин.
