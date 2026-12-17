# L17 native consumer test receipt · 1.5.41 run

## Status

**CHANGES_REQUIRED** — the natural plan request produced the real task record, graph, and HTML dashboard. The user goal and phase coverage are represented and visible. Two usability defects were observed in the real dashboard: the progress strip says there are no unknown estimates/waits while all six estimates and the finish date are unknown; and the “← ко всем задачам” control was covered by the sticky progress strip until it was scrolled into view. The latter worked after scrolling. Exact evidence follows.

## Fresh consumer session

- Native CLI: `codex exec --cd /home/roomhacker/agents-projects/LastHumanCommit --json --output-last-message <this folder>/last-message.txt <natural Russian request>`.
- Native thread ID: `01a16855-76fd-7c13-bbdb-fb384a61728d`.
- Runtime JSONL: `/home/roomhacker/.codex/sessions/2026/10/23/rollout-2026-10-23T13-36-33-01a16855-76fd-7c13-bbdb-fb384a61728d.jsonl`.
- The request described the six-week archive catalog, sources, team, 120-second search target, stages, risks and unknowns, and asked for a safe first step. It did not name LHC, skills, HTML or tools, or suggest an expected verdict.
- The session returned plan links and created `task.md`, `plan.md`, `plan.graph.json`, and `plan.html` under `/home/roomhacker/agents-projects/LastHumanCommit/.tmp/home-archive-plan-20261023/`. Copies of those artifacts are preserved in this receipt folder. No archives were connected, read, changed or imported.

## Artifact inspection

- Task record names the goal, business result, scope, six weekly phases, roles, gates, risks, unknowns, and first safe step.
- Graph contains six tasks and six leaves; all six statuses are `queued`. It records that only the plan is confirmed progress, volume/access are unknown, and starting real work requires a separate instruction. All six estimates are explicitly unknown.
- Phase coverage: inventory and safe boundaries; metadata/naming; 200-file pilot; search/open and duplicate checks; repeatable copy batches; new acceptance and handoff.
- The plan keeps unknown scan dates unknown, disambiguates mail attachments by message and attachment identity, avoids destructive duplicate handling, preserves original names, and requires copies/indexes to retain source permissions.
- HTML has no `<a href>` anchors. It has 18 buttons and clickable task rows/list items for in-page navigation and details.

## Real browser journey

Browser: Agent Browser 0.33.2 on server-100; isolated session `cdxl17v1541`, namespace `brl17v1541`, with auto-connect disabled and headless mode.

1. Opened the generated local HTML. The first snapshot returned `(empty page)` and `get url` returned `about:blank`; `plan-initial.png` records the blank page in the owning browser session. Re-opened the same file, waited for `networkidle`, and took a fresh full accessibility snapshot. The dashboard then rendered successfully.
2. The snapshot exposed the title, goal, expected business result, confirmed progress, external wait, six task rows and dependency waves. It showed `0 / 6`, `0%`, six queued tasks, unknown finish date, and six unknown estimates. The dashboard screenshot shows all key overview cards and six phases.
3. Clicked L01 “Подробнее” and L03 “Подробнее”; fresh snapshots showed their details, including the safe inventory and 200-file pilot gates. Clicked the queue filter and the “В очереди: 6 — показать задачи” summary button; the queue view and task list remained visible.
4. Clicked the L04 search task from the overview list; it opened the “Неделя 4 — поиск” detail card. Clicking “← ко всем задачам” initially failed because the sticky progress strip covered its click point. Captured and inspected `plan-return-click-error.png` before retry. `scrollintoview` brought the control below the sticky strip; a fresh snapshot confirmed it was visible, and the click then returned to the task list.
5. Closed only this browser session after capturing screenshots and fresh snapshots.

Screenshots: `plan-initial.png` (first blank attempt), `plan-dashboard-full.png` (overview), `plan-task-detail.png`, `plan-pilot-detail.png`, `plan-search-card.png`, `plan-return-click-error.png`, `plan-search-card-scrolled.png`, and `plan-returned-to-list.png`. Accessibility snapshots: `plan-accessibility-snapshot.txt`, `plan-accessibility-after-click.txt`, and `plan-accessibility-returned.txt`.

## Per-session entrypoint, manager and cache evidence

- **Per-session runtime proof:** the runtime JSONL for thread `01a16855-76fd-7c13-bbdb-fb384a61728d`, ordinal 18 (`event_msg`), records a completed in-session command reading `/home/roomhacker/.codex/plugins/cache/megamen32-plugins/last-human-commit/1.5.41/skills/last-human-commit/SKILL.md` and `.../skills/plan-artifacts/SKILL.md`, including command output. This binds the fresh thread to the exact skill paths it read. The runtime has no per-file digest.
- **Separate current manager readback:** `codex plugin list` reports `last-human-commit@megamen32-plugins` as installed and enabled, version `1.5.41`, source `/home/roomhacker/.codex/.tmp/marketplaces/megamen32-plugins/plugins/last-human-commit/native/codex`.
- **Separate cache hashes:** `skills/last-human-commit/SKILL.md` SHA-256 `a163550e077ef02e5b029b67cc91cbf707550ff9ca78e699571dd0d881e142ab`; `skills/plan-artifacts/SKILL.md` SHA-256 `0931104175fca48773a6f2ba59d0a335d814f1b402171549122f93cbb9787a68`.

Manager status and cache hashes corroborate the installed version; the in-session runtime command is the per-thread path evidence. The dashboard’s contradictory progress-strip copy and sticky overlay remain concrete findings for the owning implementation lane.
