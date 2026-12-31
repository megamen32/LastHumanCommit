---
name: model-routing
description: Choose a suitable available model and native execution route for the actual assignment.
---

# Model routing

Use LhcPlan `list_models` for the configured assignments and the live catalog. The classes are `fast`, `middle` and `frontier`; resolve the chosen class to an exact available model ID. `model-availability` covers quota and account limits.

## Pick the model before opening the thread

For a new delegated thread, use the task's assessed `complexity`; if it has no saved plan leaf, assess it using the same ladder. Use the Claude column when the selected route is Claude; on other routes use the starting class in that route's catalog.

| Complexity | Work | Starting class | Claude thread family |
| --- | --- | --- | --- |
| S | Reading, search, mechanical edits and a well-specified small change | fast | Haiku |
| M | Bounded implementation with a clear check | middle | Sonnet |
| L | Architecture, difficult diagnosis or a consequential unresolved choice | frontier | Opus |

Honor an explicit model choice. Otherwise, for a Claude thread select an exact catalog ID from the specified family on the selected harness and account. Do not select the first member of the class: a different family can share the class. If the family is unavailable or lacks a required capability, keep the selected account and provider, identify the reason, and use an eligible alternative that can do the work. Do not change the model of an existing parent or resumed thread as a side effect of this selection.

A failed cheap attempt may justify a stronger model, better context or a smaller task. Missing prices stay unknown. Keep planned model and cost estimates separate from observed execution and billed usage.

## Native execution

Prefer the active harness's supported subagents. Pass the selected model to the native thread launcher, not just in the assignment text or the plan. When Herder is the selected route, use its existing `new_or_resume`, or `create_session` followed by its message transport. Read the live schema and pass the exact selected model ID as `model`, along with the canonical cwd and stable assignment name. Preserve the same `inputId` for a delivery retry.

Use the real native source session for `sourceSessionId` and `sourceHarness` when required. A fresh independent assignment gets a distinct name; an ongoing Worker can be resumed with its useful context. Keep the user's selected parent model and account unchanged when choosing a child's model.

The assignment includes the goal, role, relevant facts, owned paths, dependencies, output and check. Use fresh context for a genuinely independent review or first-contact test. Ordinary Workers benefit from the previous decisions and attempts. A Worker delegates further only when the Lead has assigned a useful separate scope.

After an uncertain dispatch, inspect that session or receipt before sending another job. Record requested and observed model identities separately. Native quota, permission and stop decisions apply to the operation.

## Plan fields

Each leaf's `tier` is `fast|middle|frontier` and `complexity` is `S|M|L`. S is routine, M is a bounded implementation, L is a difficult or consequential choice. A missing capability can justify a different eligible tier.

Record the planned model in `plan.json.default_model` or a leaf's explicit `model`. Explicit leaf choices take precedence. Estimates and a known tariff can produce a provisional cost; they do not establish actual billed spend. `../../config/model-routing.example.json` provides configuration examples, not live availability.

Save reusable assignment outcomes in the existing task or learning record when they will improve future choices. Diagnose a tool outage as a tool outage rather than automatically downgrading a model.
