<<<<<<< HEAD
# Mermaid Visualizer

[简体中文说明](README.zh-CN.md)

Mermaid Visualizer is a platform-neutral skill for turning tasks, requirements, bug analysis, implementation plans, workflows, incidents, architecture notes, data models, and prioritization problems into the most suitable Mermaid diagram.

It is designed for skill marketplaces, GitHub distribution, and any assistant/runtime that can load a folder containing `SKILL.md`.

## Trigger Conditions

Use this skill when a user asks to:

- Draw, visualize, map, diagram, or turn something into Mermaid.
- Choose the right diagram type for a task, requirement, bug, architecture, incident, data model, schedule, or priority list.
- Summarize a bug analysis, incident, or root cause visually.
- Break down requirements, acceptance criteria, implementation steps, or user journeys.
- Explain API calls, async events, state transitions, or data relationships.
- Save the visualization as a Markdown document under `docs/` or another documentation directory.

Example trigger phrases:

- "Turn this bug analysis into the right Mermaid diagram."
- "Visualize these requirements."
- "Draw the API flow."
- "Map the state transitions."
- "Prioritize these items as a quadrant chart."
- "Save this diagram to docs as Markdown."

## What It Does

When triggered, the skill:

1. Classifies the scenario: bug/RCA, requirement, implementation plan, architecture, interaction flow, state lifecycle, incident timeline, schedule, data model, user journey, or prioritization.
2. Chooses the Mermaid type that fits the information shape.
3. Outputs a Mermaid fenced code block only when the current surface can render it, or when raw Mermaid is explicitly requested.
4. Adds only short notes for assumptions, unknowns, why this diagram was chosen, or next actions.
5. Writes Markdown and optionally HTML artifacts when the console cannot render Mermaid.

For plain consoles, the preferred output is a file path, not raw Mermaid text.

## Diagram Selection

| Scenario | Recommended Diagram |
| --- | --- |
| Bug/root-cause analysis | `flowchart TD`; use `sequenceDiagram` for race conditions or service ordering |
| Requirements and scope | `mindmap`; use `flowchart TD` for acceptance behavior |
| Implementation plan | `flowchart TD`; use `gantt` when dates or parallel workstreams exist |
| API/service interaction | `sequenceDiagram` |
| Component topology | `flowchart LR` |
| State lifecycle | `stateDiagram-v2` |
| Incident chronology | `timeline`; add RCA `flowchart TD` when explaining why |
| Data/domain model | `erDiagram` |
| User experience | `journey` |
| Prioritization | `quadrantChart` |
| Simple numeric proportions | `pie` |

Detailed patterns and templates live in [references/visual-patterns.md](references/visual-patterns.md).

## Output Location

Render-capable output:

- Inline Mermaid fenced block in the assistant response, Markdown preview, GitHub, or another Mermaid-aware renderer.

Plain console output:

- Save an artifact and tell the user where to view it.
- Prefer `docs/<slug>.html` for a browser-rendered view.
- Also write `docs/<slug>.md` when the user wants documentation source.
- A custom directory when the user specifies another path.

The bundled helper script can write Markdown files:

```bash
python scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --body body.md --format both
```

You can also pass body content directly:

```bash
python scripts/write_mermaid_doc.py --title "Bug Analysis" --slug bug-analysis --format both --body-text '```mermaid
flowchart TD
  symptom["Symptom"] --> cause["Cause"]
  cause --> fix["Fix"]
```'
```

Outputs:

```text
docs/bug-analysis.md
docs/bug-analysis.html
```

Open the HTML file in a browser for a rendered diagram. The HTML renderer uses Mermaid from a CDN.

## Demo

User request:

```text
Visualize this bug: login occasionally fails. The frontend receives 401 after token refresh. Logs show two refresh calls racing. The older refresh response overwrites the newer token. We need to serialize refresh calls, ignore stale responses, and test concurrent requests.
```

Because this is a race condition across frontend/auth interactions, the skill should choose `sequenceDiagram` instead of a generic flowchart:

```mermaid
sequenceDiagram
  participant UI as Frontend
  participant API
  participant Auth
  UI->>API: Request with expired token
  API-->>UI: 401
  par Refresh call A
    UI->>Auth: Refresh token
  and Refresh call B
    UI->>Auth: Concurrent refresh
  end
  Auth-->>UI: Newer token response
  Auth-->>UI: Older token response
  Note over UI: Older response must be ignored
  UI->>API: Retry with current token
```

Short note:

```text
Why this diagram: sequenceDiagram shows the concurrent refresh ordering problem more clearly than a causal flowchart.
```

## Installation

Copy or clone this folder into the skill directory used by your assistant/runtime. The portable package contents are:

```text
mermaid-visualizer/
  SKILL.md
  README.md
  README.zh-CN.md
  agents/openai.yaml
  examples/demo.md
  references/visual-patterns.md
  scripts/write_mermaid_doc.py
```

`agents/openai.yaml` is optional UI metadata for runtimes that support it. The core behavior is described in `SKILL.md`; detailed reusable diagram patterns are in `references/visual-patterns.md`.
=======
# mermaid-visualizer
Mermaid Visualizer 是一个平台无关的 skill，用于把任务、需求、Bug 分析、实现计划、业务流程、事故复盘、架构说明、数据模型和优先级排序问题转换成合适的 Mermaid 图。  它的重点不是“总是画流程图”，而是根据场景选择更合适的图：交互用时序图，状态用状态图，计划用甘特图，数据关系用 ER 图，优先级用象限图。
>>>>>>> bfeb8bd062406f0f26c7f87a670afb8b94e47262
