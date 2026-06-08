---
name: mermaid-visualizer
description: Convert tasks, requirements, implementation plans, bug analysis, incident reports, architecture notes, workflows, decision logic, code investigation findings, and project schedules into the most suitable Mermaid diagram for the scenario. Use when the user asks to draw, visualize, map, diagram, summarize visually, produce a Mermaid graph, choose a diagram type, explain a complex flow, or save the visualization as Markdown/HTML under docs/ or another documentation directory.
---

# Mermaid Visualizer

## Core Behavior

Turn complex information into the right Mermaid diagram for the job. Do not merely default to a flowchart when another diagram would communicate the scenario better.

Default output depends on the viewing surface. If the current surface can render Mermaid, show a Mermaid fenced block directly:

````markdown
```mermaid
flowchart TD
  A["Input"] --> B["Analysis"]
```
````

If the current surface is a plain console or terminal that will show Mermaid only as raw text, do not dump the Mermaid block by default. Save the visualization to a Markdown file and, when useful, an HTML file, then tell the user the path(s) to open. Keep prose short. The rendered artifact is the primary output.

This skill is platform-neutral. Do not assume a specific agent product, IDE, repository host, operating system, or terminal. If a helper path is needed, resolve it relative to this skill directory.

## Diagram Selection

Choose by user intent and information shape:

- `flowchart TD`: use for task plans, bug cause paths, decision logic, troubleshooting, implementation steps, and mixed analysis where order and branching matter.
- `sequenceDiagram`: use for interactions across users, UI, services, APIs, queues, callbacks, retries, auth handshakes, and request/response flows.
- `stateDiagram-v2`: use for lifecycles, status transitions, retry/backoff behavior, mode switching, permissions, locks, and finite state machines.
- `mindmap`: use for requirement decomposition, feature taxonomy, brainstorming, project scope, and concept maps.
- `timeline`: use for incident chronology, release history, investigation events, and milestones where exact or relative ordering matters.
- `gantt`: use for dated plans, schedules, milestones, parallel workstreams, and delivery sequencing.
- `erDiagram`: use for domain models, database tables, ownership relationships, and data shape explanations.
- `journey`: use for user experience journeys, support workflows, onboarding, and pain-point mapping.
- `quadrantChart`: use for prioritization by impact/effort, risk/confidence, value/complexity, or urgency/importance.
- `pie`: use only for simple proportions when the input contains explicit numeric shares.

If multiple views are useful, output a small diagram set:

1. Overview diagram.
2. Detail diagram for the most important flow, state, cause, or data relation.
3. Verification or next-action diagram when relevant.

For richer scenario guidance and templates, read `references/visual-patterns.md`.

## Workflow

1. Classify the request: bug/RCA, requirement, implementation plan, architecture, interaction flow, state lifecycle, incident timeline, schedule, prioritization, data model, or user journey.
2. Identify the information shape: sequence, branch, hierarchy, state, time, data relation, schedule, priority matrix, or user experience.
3. Select the Mermaid type using the selection rules.
4. Extract only supported facts from the prompt or discovered context.
5. Build concise nodes; prefer the user's language for labels.
6. Choose the output surface:
   - Render-capable chat or Markdown surface: print the Mermaid block first.
   - Plain console or non-rendering terminal with filesystem access: write an artifact and report the path instead of printing raw Mermaid.
   - No filesystem access: print the Mermaid block as a fallback.
7. Add a short "Notes" section only for assumptions, unknowns, or suggested next actions.

## Trigger Handling

Use this skill when the user asks for any of these outcomes:

- "draw this", "visualize this", "map this", "make a diagram", "turn this into Mermaid", or "choose the right diagram".
- Analyze a bug, incident, root cause, task, requirement, architecture, API flow, state machine, data model, schedule, or prioritization problem visually.
- Break down requirements, acceptance criteria, workflows, user journeys, implementation tasks, or code investigation findings.
- Produce or save a Markdown document containing the visualization.
- Save the output under `docs/`, a project documentation folder, or a user-specified path.

If the user only asks for a normal written explanation and a diagram would not reduce complexity, answer normally.

## Output Shape

For inline output:

1. Mermaid fenced block first.
2. Optional short notes after the diagram.
3. Optional "Why this diagram" sentence when the diagram type may not be obvious.

Use inline output only when Mermaid is likely to render, or when the user explicitly asks for raw Mermaid.

For saved artifact output:

- Title.
- Context summary in 1-3 bullets.
- Mermaid diagram block.
- Assumptions or unknowns.
- Next actions or validation checks, if relevant.
- Markdown path for repository documentation.
- HTML path for browser viewing when the user needs a rendered local view.

Use `scripts/write_mermaid_doc.py --format both` to standardize file output when useful. If Python is unavailable, create the Markdown file directly with the same structure and report the path.

## Quality Rules

- Use quoted labels for non-ASCII text, punctuation, parentheses, slashes, or long phrases.
- Keep node ids ASCII and stable, such as `A`, `B`, `api`, `db`, `fix1`.
- Prefer one strong diagram over several weak diagrams.
- Use multiple diagrams only when they reveal different dimensions.
- Avoid dense paragraphs inside nodes; split complicated ideas into multiple nodes.
- Group related areas with `subgraph` when it improves scanning.
- Show uncertainty explicitly with nodes like `unknown["To confirm"]` instead of hiding it.
- Do not invent facts that are not in the prompt or discovered context.
- If information is too thin for a useful diagram, ask one concise clarification question or produce a clearly marked skeleton.

## Scenario Patterns

Use these defaults unless the input strongly suggests another shape:

- Bug/RCA: `flowchart TD` for symptom to cause to fix; add `sequenceDiagram` if the bug is caused by service/API ordering.
- Requirements: `mindmap` for scope; `flowchart TD` for acceptance flow; `journey` for user experience.
- Implementation plan: `flowchart TD` for work breakdown; `gantt` when dates or parallel tracks exist.
- Architecture/API: `sequenceDiagram` for runtime calls; `flowchart LR` for component topology; `erDiagram` for data structure.
- State lifecycle: `stateDiagram-v2`.
- Incident report: `timeline` for chronology; `flowchart TD` for root cause and remediation.
- Prioritization: `quadrantChart`.
- Data model: `erDiagram`.

## Saving Artifacts

Run the bundled helper from the current repository or project root:

```bash
python path/to/mermaid-visualizer/scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --body path/to/body.md --format both
```

The helper creates `docs/` if needed. With `--format both`, it writes `docs/<slug>.md` and `docs/<slug>.html`. The HTML file renders Mermaid in a browser using Mermaid from a CDN. If `--slug` is omitted, it derives one from the title. Use `--output-dir` to write somewhere other than `docs`.

The body file, or `--body-text`, should contain the Mermaid fenced block and short notes.

After saving artifacts, respond with the path(s), for example:

```text
Diagram saved:
- docs/bug-analysis.md
- docs/bug-analysis.html
Open the HTML file in a browser for a rendered view.
```
