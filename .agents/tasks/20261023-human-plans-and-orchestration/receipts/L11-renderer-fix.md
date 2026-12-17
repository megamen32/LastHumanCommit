# Квитанция L11: исправление renderer

Дата: 2026-10-23  
Исходное наблюдение: `consumer-tests/full/browser-result.md`, локальная страница `plan.html`.

## Изменение

- Непустой `current_progress` теперь открывает блок «Подтверждённый прогресс и внешние ожидания» сразу; значение остаётся экранированным и видно в HTML без клика.
- `eta_overdue` рассчитывается только при ненулевом остатке. Для законченного плана с 5/5 и 0 минутами прогноз больше не сообщает, что срок прошёл и остаток не начался.
- Изменён canonical renderer и два связанных тестовых файла. Package синхронизирован штатным скриптом; версия не менялась.

## Проверки

- RED: `pytest -q tests/test_lhc_grid_regressions.py -k 'completed_plan_does_not_render_an_overdue_forecast or technical_brief_stays_folded'` — обе новые проверки упали до фикса: завершённый план получил `eta_overdue=True`, блок прогресса не имел атрибута `open`.
- GREEN: `pytest -q tests/test_lhc_grid.py tests/test_lhc_grid_regressions.py tests/test_lhc_plan_graph_sync.py` — `99 passed in 6.27s`.
- Генерация: `python3 plugins/last-human-commit/scripts/sync_skills.py` — `synced 25 skills`.
- Сверка: `python3 plugins/last-human-commit/scripts/sync_skills.py --check` — `parity: PASS (25 skills)`.
- Проверка пакета: `python3 plugins/last-human-commit/scripts/validate.py` — `plugin validation: PASS`, skills=25, canonical=PASS, parity=PASS.
- `git diff --check -- src/common/tools/lhc_grid.py tests/test_lhc_grid.py tests/test_lhc_grid_regressions.py plugins/last-human-commit` — exit 0.

## Изменённые файлы и SHA-256

- `src/common/tools/lhc_grid.py` — `5aa3b16a254124c1a0794f30ef05cd7b09ff380a4d5cc280aca5a8b8b7a5ef4f`
- `tests/test_lhc_grid.py` — `2c2a391d410637c90c977d7a1bf3f0e0d80d101ea8058afe35c15cff2f156171`
- `tests/test_lhc_grid_regressions.py` — `1b514e0131fcbb291bd294a1739d449047dde670e81a47f134ee06584e30210c`
- `plugins/last-human-commit/tools/lhc_grid.py` — `5aa3b16a254124c1a0794f30ef05cd7b09ff380a4d5cc280aca5a8b8b7a5ef4f`
- `plugins/last-human-commit/native/codex/tools/lhc_grid.py` — `5aa3b16a254124c1a0794f30ef05cd7b09ff380a4d5cc280aca5a8b8b7a5ef4f`
- `plugins/last-human-commit/common/tools/lhc_grid.py` — `81078ee5f5569238fe8f65f76f1731bf86b64545ca135bb64c6a9475cf2e31b9`
- `plugins/last-human-commit/native/codex/common/tools/lhc_grid.py` — `81078ee5f5569238fe8f65f76f1731bf86b64545ca135bb64c6a9475cf2e31b9`

## Границы результата

Тесты подтверждают renderer на уровне исходного кода и синхронность package. Установка/публикация, повторный browser run на финальном `plan.html` и пользовательская приёмка не выполнялись; PASS этих этапов не заявляется. Коммитов нет. Чужие task-файлы и `consumer-tests/` сохранены без изменений этой работы.
