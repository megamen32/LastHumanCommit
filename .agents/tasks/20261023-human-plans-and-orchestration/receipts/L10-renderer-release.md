# Квитанция L10: выпуск renderer fix

## Результат

Renderer fix выпущен как LHC `1.5.38`: source/test/package версии опубликованы в `origin/main`, Codex marketplace `megamen32-plugins` обновлён, установленный пакет прочитан обратно как `last-human-commit@megamen32-plugins` версии `1.5.38` (`installed=true`, `enabled=true`). SHA локального `HEAD` и `origin/main`: `e0792e30d5f596c4cb2bdfebbf14b772c4f94738`.

Активную текущую release-сессию перезагруженной не считаю. Новый установленный пакет сам по себе не доказывает, что уже открытая сессия загрузила новую версию.

## Объём и сохранённый WIP

Сверены `src/common/skills/lhc-update-agents/SKILL.md`, `src/common/skills/release/SKILL.md`, `L11-renderer-fix.md` и `followup-release-protocol.md`. Перед staging все 7 source/test/generated файлов L11 побайтно совпали с SHA-256 из receipt. `consumer-tests/`, `task.md`, `progress.md`, `plan.md`, `plan.graph.json`, `plan.html` и чужие receipts не включались в commit и не изменялись этой release-работой.

Scoped commit `e0792e30d5f596c4cb2bdfebbf14b772c4f94738`, сообщение `Fix task plan renderer status and forecasts`, содержит ровно 19 путей: 7 путей L11 и 12 согласованных package/version/changelog/readme путей:

- L11: `src/common/tools/lhc_grid.py`, `tests/test_lhc_grid.py`, `tests/test_lhc_grid_regressions.py`, `plugins/last-human-commit/tools/lhc_grid.py`, `plugins/last-human-commit/native/codex/tools/lhc_grid.py`, `plugins/last-human-commit/common/tools/lhc_grid.py`, `plugins/last-human-commit/native/codex/common/tools/lhc_grid.py`.
- Версия `1.5.38`: корневые `README.md`, `.claude-plugin/marketplace.json`, `adapters/hermes/plugin/plugin.yaml`; package `plugins/last-human-commit/plugin.json`, `plugin.yaml`, `.codex-plugin/plugin.json`, `.claude-plugin/plugin.json`, `.zcode-plugin/plugin.json`, `com.nousresearch.hermes/plugin.yaml`, `native/codex/.codex-plugin/plugin.json`, `README.md`, `CHANGELOG.md`.

До commit fetch подтвердил base `7bb1c3cc0728b1b001730bac9a200f895631802c`; перед push повторный fetch не обнаружил движения `origin/main`. `git push origin main` завершился успешно; `git ls-remote origin refs/heads/main` и локальный `HEAD` оба вернули commit `e0792e30d5f596c4cb2bdfebbf14b772c4f94738`.

## Проверки

- `python3 plugins/last-human-commit/scripts/sync_skills.py` — `synced 25 skills`.
- `python3 plugins/last-human-commit/scripts/sync_skills.py --check` — `parity: PASS (25 skills)`.
- `python3 plugins/last-human-commit/scripts/validate.py` — PASS, canonical и parity по 25 skills.
- `pytest -q tests/test_lhc_grid.py tests/test_lhc_grid_regressions.py tests/test_lhc_plan_graph_sync.py` — `99 passed in 7.11s`.
- `git diff --check` по release paths — PASS.
- Общий `python3 tests/validate.py` запущен, затем остановлен по указанию владельца на ~42%; итогового сводного результата этого запуска нет, PASS ему не присваивается. На ~30% появились 5 известных failures `test_lhc_merged_page.py`. Предыдущая проверка на том же base в `followup-release-protocol.md` зафиксировала `1171 passed, 5 failed`: тесты плана не стартовали из-за отсутствующего Mac fixture `/Users/user/Documents/ServerAdministartion/.tmp/airlock-audit/audit-data.json`. Для этого renderer delta релевантны узкие 99 тестов выше.

## Установка и readback

Штатные команды после подтверждения remote SHA:

```text
codex plugin marketplace upgrade megamen32-plugins
codex plugin add last-human-commit@megamen32-plugins
codex plugin list --json
```

Upgrade завершился успешно; `add` вернул установленный root `/home/roomhacker/.codex/plugins/cache/megamen32-plugins/last-human-commit/1.5.38`. `codex plugin list --json` подтвердил `last-human-commit@megamen32-plugins`, версия `1.5.38`, `installed=true`, `enabled=true`, Git marketplace `https://github.com/megamen32/LastHumanCommit.git`. В installed cache версия и renderer code SHA совпали: `tools/lhc_grid.py` — `5aa3b16a254124c1a0794f30ef05cd7b09ff380a4d5cc280aca5a8b8b7a5ef4f`; `common/tools/lhc_grid.py` — `81078ee5f5569238fe8f65f76f1731bf86b64545ca135bb64c6a9475cf2e31b9`.

Manager readback также показывает отдельный `last-human-commit@fleet-lhc` `1.5.36` как установленный и enabled. Этот legacy package не менялся и не удалялся; двум fresh consumer-тестерам нужно фиксировать фактически загруженные plugin ID и версию, чтобы принять именно `last-human-commit@megamen32-plugins` `1.5.38`. Текущую активную сессию за reload не выдавать.

## Следующий сигнал двум независимым browser/consumer testers

«Начинайте два независимых browser/consumer acceptance на свежих Codex-сессиях с `last-human-commit@megamen32-plugins` `1.5.38`. Сначала подтвердите фактически загруженные plugin ID и версию. Через реальный browser path проверьте оба случая: при текущем прогрессе блок деталей раскрыт; у завершённого плана с истёкшими оценками нет просроченного прогноза. Запишите наблюдения и версию своего consumer; уже открытую release-сессию не считать перезагруженной. Если среда выбирает `fleet-lhc` `1.5.36`, остановите acceptance для 1.5.38 и сообщите точный loaded identity.»
