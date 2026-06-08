# Visual Patterns

Use this reference when a request needs better diagram selection than a simple flowchart.

## Decision Matrix

| Scenario | Best Mermaid Type | Use When | Avoid When |
| --- | --- | --- | --- |
| Bug/RCA | `flowchart TD` | The user gives symptom, evidence, suspected cause, fix, and verification. | The core issue is message ordering across systems; use `sequenceDiagram`. |
| API/service interaction | `sequenceDiagram` | Actors exchange calls, callbacks, events, retries, or tokens. | The user wants static component ownership; use `flowchart LR`. |
| State lifecycle | `stateDiagram-v2` | Objects move through statuses, locks, retry states, or modes. | The user only describes a one-time task plan. |
| Requirement scope | `mindmap` | The user lists features, constraints, actors, outputs, and edge cases. | The user needs step-by-step acceptance behavior; use `flowchart TD`. |
| User experience | `journey` | The user describes user actions, feelings, pain points, or service flow. | The user needs backend request order; use `sequenceDiagram`. |
| Incident chronology | `timeline` | The user gives events in time order. | The user asks why it happened; add an RCA `flowchart TD`. |
| Delivery plan | `gantt` | Dates, durations, milestones, or parallel tracks are present. | There are no dates; use `flowchart TD`. |
| Data/domain model | `erDiagram` | Entities, tables, fields, ownership, or relationships matter. | The user asks about API call order; use `sequenceDiagram`. |
| Prioritization | `quadrantChart` | Items need impact/effort, value/risk, or urgency/importance placement. | The user has no comparable items. |
| Simple proportions | `pie` | Explicit numeric percentages or counts are provided. | The user asks for causality or workflow. |

## Scenario Templates

### Bug/RCA

Use a flowchart for local causality:

```mermaid
flowchart TD
  symptom["Symptom"] --> repro["Reproduction path"]
  repro --> evidence["Evidence"]
  evidence --> cause{"Likely cause"}
  cause --> fix["Fix"]
  fix --> verify["Verification"]
```

Use a sequence diagram when timing or racing calls are central:

```mermaid
sequenceDiagram
  participant UI
  participant API
  participant Auth
  UI->>API: Request with expired token
  API-->>UI: 401
  UI->>Auth: Refresh token
  UI->>Auth: Concurrent refresh
  Auth-->>UI: Older token response
  Auth-->>UI: Newer token response
  Note over UI: Stale response must not overwrite current token
```

### Requirements

Use a mindmap for scope:

```mermaid
mindmap
  root((Requirement))
    Goal
    Users
    Inputs
    Core flow
    Edge cases
    Acceptance checks
```

Use a flowchart for acceptance behavior:

```mermaid
flowchart TD
  start["User starts flow"] --> input["Provides input"]
  input --> valid{"Valid?"}
  valid -->|Yes| success["Expected output"]
  valid -->|No| error["Actionable error"]
  success --> accept["Acceptance check"]
  error --> accept
```

### Implementation Plan

Use a flowchart when there are no dates:

```mermaid
flowchart TD
  current["Current state"] --> change["Planned changes"]
  change --> files["Affected files/modules"]
  files --> tests["Minimal verification"]
  tests --> risks["Risks and rollback points"]
```

Use Gantt when scheduling matters:

```mermaid
gantt
  title Delivery Plan
  dateFormat  YYYY-MM-DD
  section Build
  Design changes      :a1, 2026-01-01, 2d
  Implement feature   :a2, after a1, 3d
  section Verify
  Test and review     :a3, after a2, 2d
```

### Architecture/API Flow

Use sequence diagrams for runtime behavior:

```mermaid
sequenceDiagram
  participant User
  participant UI
  participant API
  participant DB
  User->>UI: Submit action
  UI->>API: POST request
  API->>DB: Persist/read data
  DB-->>API: Result
  API-->>UI: Response
  UI-->>User: Updated view
```

Use flowchart LR for component topology:

```mermaid
flowchart LR
  UI["Frontend"] --> API["API service"]
  API --> Worker["Background worker"]
  API --> DB[("Database")]
  Worker --> Queue[("Queue")]
```

### State Lifecycle

```mermaid
stateDiagram-v2
  [*] --> Pending
  Pending --> Running
  Running --> Succeeded
  Running --> Failed
  Failed --> Retrying
  Retrying --> Running
  Succeeded --> [*]
```

### Incident Report

Use timeline for chronology:

```mermaid
timeline
  title Incident Timeline
  09:00 : Alert fires
  09:05 : Triage starts
  09:20 : Cause identified
  09:35 : Mitigation deployed
  10:00 : Service recovered
```

Add RCA flowchart if the user asks why:

```mermaid
flowchart TD
  alert["Alert"] --> impact["User impact"]
  impact --> cause["Root cause"]
  cause --> mitigation["Mitigation"]
  mitigation --> prevention["Prevention"]
```

### Prioritization

```mermaid
quadrantChart
  title Impact vs Effort
  x-axis Low Effort --> High Effort
  y-axis Low Impact --> High Impact
  quadrant-1 Strategic bets
  quadrant-2 Quick wins
  quadrant-3 Reconsider
  quadrant-4 Fill-ins
  "Item A": [0.25, 0.80]
  "Item B": [0.70, 0.65]
```
