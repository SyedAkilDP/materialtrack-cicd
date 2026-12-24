# MaterialTrack — CI/CD architecture

MaterialTrack is a generic engineering and construction inventory validation demo inspired by the material tracking needs of project sites. It uses synthetic records only and is not an actual L&T system or a company data integration.

```mermaid
flowchart LR
  A["Python / Flask source"] --> B["GitHub branches and PR"]
  B --> C["CI: Ruff + Pytest"]
  C --> D["Verification: Docker build, Trivy, smoke tests"]
  D --> E["Verified Docker image artifact"]
  E --> G["CD: production environment approval"]
  G --> H["GHCR image digest"]
  H --> I["Render production web service"]
  I --> J["Live /version + /health + /dashboard"]
```

## Job and step explanation

All automation is defined in `.github/workflows/pipeline.yml`. GitHub Actions runs jobs on isolated Ubuntu runners. A job's steps are sequential; the jobs use `needs` to enforce ordering and success.

| Job | Steps | Purpose |
|---|---|---|
| CI - Code Quality and Tests | Validate PR branch path; checkout; setup Python & dependency cache; install; Ruff; Pytest | Enforce promotion path, consistent interpreter, static analysis and behavioral correctness |
| Verification - Container and Security | Checkout; build image with commit and run identity; Trivy full report then enforcement scan; start container; readiness; smoke test dashboard, API and version; save/upload image for production; logs and cleanup | Verify the runtime image, identify security findings, reject fixable high/critical vulnerabilities, validate real HTTP behavior and preserve the tested artifact |
| CD - Publish and Deploy | Download artifact; load; GHCR login; tag/push; extract digest; trigger Render hook; verify live release | Publish only the image that passed previous stages, deploy its immutable reference, confirm that the expected release is live |

Trivy reports all HIGH/CRITICAL vulnerabilities. The hard gate blocks those with available fixes. Unfixed findings are still visible and require documented risk review; this is a practice policy, not proof of a vulnerability-free image. A scan operational error also fails the scan. Third-party actions and base images should be pinned and periodically updated for a production system; this exercise uses release tags and a pull-on-build base image.

## Environments

Only production is hosted on Render for this exercise. Dev and test are branch-level integration/verification gates, not separate live deployment environments. Production uses one image-backed service. The server does not need a database: the validation API processes submitted JSON in memory, and the example inventory is static. Real persistent stock transactions would need storage, authentication and audit controls.

## Diagnose a failed run

Open GitHub → Actions → select run → select failed job → expand the red step. Ruff prints file/line; Pytest prints assertion or collection failure; Trivy prints target/package/CVE/fixed version; Docker errors show build or startup details; smoke tests show failed HTTP/response checks. CD remains skipped if verification fails. Production verification failure after a deploy request requires investigation or rollback, not a claim of successful deployment.
