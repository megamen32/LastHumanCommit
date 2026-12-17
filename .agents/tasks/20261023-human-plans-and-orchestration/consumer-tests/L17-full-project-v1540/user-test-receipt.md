# L17 consumer test receipt

## Status

**STOP_MISSING_REAL_SURFACE**

## Fresh native Codex session

- Command: `codex exec --cd /home/roomhacker/agents-projects/LastHumanCommit --json --output-last-message <this-folder>/last-message.txt <Russian request>`
- CLI `thread.started` ID: `01a16847-f7e6-7c20-8a32-c75e60b1be20`
- Runtime JSONL: `/home/roomhacker/.codex/sessions/2026/10/23/rollout-2026-10-23T13-21-49-01a16847-f7e6-7c20-8a32-c75e60b1be20.jsonl`
- Output file: `last-message.txt`

The session produced a readable six-week Russian plan, assigned the stated team roles, covered the four sources, proposed metadata/naming and duplicate handling, gated the 200-file sample on inventory, included search checks, kept originals untouched, and called out unknown volume, import speed and network-drive access. Its first safe step was a read-only source inventory.

## Missing real surface

The isolated output folder contained only `last-message.txt`; no `plan.html` or other project-plan artifact was created. Consequently there was no real browser surface to open, no accessibility snapshot, click-through, visual inspection or screenshot. No plan artifact was synthesized by the tester.

## Runtime entrypoint evidence

The fresh thread has an associated runtime JSONL. Its startup/context records show injected project instructions and a skill catalog containing the LHC package location, but do not directly bind this thread to an exact loaded entrypoint path/hash/version. Exact loaded-entrypoint proof: **UNKNOWN** (the unavailable layer is per-session runtime loader provenance).

Separate current plugin-manager readback: `codex plugin list` reports `last-human-commit@megamen32-plugins` as installed and enabled, version `1.5.40`, source `/home/roomhacker/.codex/.tmp/marketplaces/megamen32-plugins/plugins/last-human-commit/native/codex`. Separate installed skill-cache hash: `/home/roomhacker/.codex/plugins/cache/megamen32-plugins/last-human-commit/1.5.40/skills/last-human-commit/SKILL.md` SHA-256 `30932164a69722b7ef1f092ef507b869f293c55381a0067eee835b690daf1495`. Neither manager state nor matching cache metadata proves which exact file/hash/version this specific thread loaded.

## Consumer observations

- Goal/result: described in the message, not represented in a rendered plan artifact.
- Statuses and confirmed progress: the response provides phase gates and expected results, but no machine-readable plan status/progress state.
- Unknowns: source volume, import throughput and network-drive availability are explicitly retained as unknown.
- Phase coverage: inventory, metadata/rules, 200-file sample, search/duplicate checks, batched remainder import, and handoff are all included.
- Internal links/navigation: unavailable because no `plan.html` exists.
- Real file operations/imports: none performed.
