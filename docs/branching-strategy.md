# Branch strategy and controlled promotion

```mermaid
flowchart TD
  F["feature/* — developer changes"] --> P1["Manual PR: feature → dev"]
  P1 --> C1["CI + container verification"]
  C1 --> D{"Required checks pass?"}
  D -- No --> X["Stop / fix on source branch"]
  D -- Yes --> A1["Review and merge PR"]
  A1 --> DEV["dev — integration"]
  DEV --> P2["Manual PR: dev → test"]
  P2 --> C2["CI + container verification"]
  C2 --> A2{"Checks and review pass?"}
  A2 -- No --> X
  A2 -- Yes --> TEST["test — verification"]
  TEST --> P3["Manual PR: test → production"]
  P3 --> C3["CI + container verification"]
  C3 --> A3{"Checks and review pass?"}
  A3 -- No --> X
  A3 -- Yes --> PROD["production — merge"]
  PROD --> V["CI + verify merged commit"]
  V --> G{"Production environment approval"}
  G -- Approved --> CD["Publish exact verified image to GHCR"]
  CD --> R["Render deploy by image digest"]
  R --> H["Verify live release identity and health"]
  G -- Rejected --> X
```

## Promotion rules

| Source | Target | Purpose | Required gate |
|---|---|---|---|
| feature/* | dev | Integrate a discrete change | PR, CI + verification |
| dev | test | Promote integrated code | PR, CI + verification |
| test | production | Approve release candidate | PR, CI + verification, production environment gate before CD |

Use **merge commits** across long-lived branches. A pull request is created manually in GitHub, with source (compare) and target (base) explicitly set. Required checks must pass. An independent reviewer with appropriate access is required for a real peer-review policy. A solo training repository uses required checks and a manual merge; self-approval of a production deployment, if configured, is a demonstration only. An author cannot approve their own PR. Never represent a solo merge as peer approval.

No direct updates to protected long-lived branches after initialization. The workflow validates the source/target path for PRs; GitHub branch protection enforces PR-only updates. A failed job prevents dependent jobs from running.
