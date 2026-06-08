# Demo: Choose the Right Mermaid Diagram

## Demo 1: Race Condition Bug

### User Request

```text
Visualize this bug: login occasionally fails. The frontend receives 401 after token refresh. Logs show two refresh calls racing. The older refresh response overwrites the newer token. We need to serialize refresh calls, ignore stale responses, and test concurrent requests.
```

### Why This Diagram

The problem is caused by cross-service ordering and concurrent refresh calls, so `sequenceDiagram` is more useful than a generic flowchart.

### Mermaid Output

In a plain console, save the artifact and report paths instead of printing raw Mermaid:

```text
Diagram saved:
- docs/login-refresh-race.md
- docs/login-refresh-race.html

Open docs/login-refresh-race.html in a browser for a rendered view.
```

In a Mermaid-capable surface, inline output is acceptable:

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

## Demo 2: Requirement Scope

### User Request

```text
Visualize requirements for an admin export feature: admins choose date range, file type, and filters; exports run asynchronously; users can download completed files; failures should show retry guidance.
```

### Mermaid Output

```mermaid
mindmap
  root((Admin Export))
    Inputs
      Date range
      File type
      Filters
    Flow
      Submit export
      Async processing
      Download completed file
    Edge cases
      Failure
      Retry guidance
    Users
      Admin
```

## Demo 3: State Lifecycle

### User Request

```text
Draw the lifecycle for an async export job: queued, running, succeeded, failed, retrying, canceled.
```

### Mermaid Output

```mermaid
stateDiagram-v2
  [*] --> Queued
  Queued --> Running
  Running --> Succeeded
  Running --> Failed
  Running --> Canceled
  Failed --> Retrying
  Retrying --> Running
  Succeeded --> [*]
  Canceled --> [*]
```

## Demo 4: Prioritization

### User Request

```text
Prioritize these ideas visually by impact and effort: cache export results, add CSV streaming, build PDF export, add email notification.
```

### Mermaid Output

```mermaid
quadrantChart
  title Impact vs Effort
  x-axis Low Effort --> High Effort
  y-axis Low Impact --> High Impact
  quadrant-1 Strategic bets
  quadrant-2 Quick wins
  quadrant-3 Reconsider
  quadrant-4 Fill-ins
  "Cache export results": [0.25, 0.75]
  "CSV streaming": [0.45, 0.85]
  "PDF export": [0.80, 0.60]
  "Email notification": [0.30, 0.45]
```
