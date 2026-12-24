# Deployment and demo guide

## 1 — Verify locally

Run Ruff and Pytest. Check that the existing dashboard loads, its sample and validation buttons work, and `/health` plus `/version` return HTTP 200. The supplied overlay assumes it calls `/sample` and `/validate` with a JSON array; if the existing JavaScript uses different endpoint names, align those routes or the frontend. Do not remove the existing templates/static files.

## 2 — Initialize GitHub

Use a new, **empty** personal public repository named `materialtrack-cicd` only if all content is synthetic/approved for disclosure and the repository has not already been created. Do not add company data or secrets.

For a project that does not already have Git history:

```powershell
git init -b production
git add .gitignore .dockerignore Dockerfile requirements.txt requirements-dev.txt README.md app tests data docs .github/workflows/pipeline.yml
git diff --cached --stat
git status
git commit -m "feat: initialize MaterialTrack CI-CD architecture"
git remote add origin https://github.com/SyedAkilDP/materialtrack-cicd.git
git push -u origin production
git switch -c dev
git push -u origin dev
git switch production
git switch -c test
git push -u origin test
git switch dev
```

If Git or origin already exists, inspect `git status`, `git branch -a`, `git remote -v` and adapt instead of reinitializing, overwriting or force pushing. Ensure production is the default branch in the repository settings.

The initial production workflow publishes to GHCR without deploying while `DEPLOY_ENABLED` is absent. Its first successful run creates the package. The artifact is the same image as verified; no rebuild occurs in CD.

## 3 — Branch protection

Under GitHub repo Settings → Branches (or Rulesets), create rules for dev, test and production. For each:

- Require a pull request before merging.
- Require these exact status checks: **CI - Code Quality and Tests** and **Verification - Container and Security**. Wait for successful workflow runs so checks appear.
- Enable up-to-date checks where appropriate; disallow force pushes and deletions; apply protection to administrators if appropriate.
- For individual practice, approval count 0 is necessary if no other reviewer is available. A real collaborative repository should require an independent approving reviewer; invite the teammate with suitable permissions, then request their review on the PR.
- Do not make the production-only CD job a branch-required PR check.

Keep merge commits enabled. Do not rely on squash merges between long-running promotion branches; they may cause divergent history and confusing promotions.

## 4 — GHCR and Render

1. After bootstrap publish, open the GitHub package `materialtrack-cicd`, confirm synthetic content, and turn package visibility public (authorized for this personal practice). Do not expose a private company image.
2. Create a Render Web Service from an existing image. Image: `ghcr.io/syedakildp/materialtrack-cicd:production`. Select a free plan if available; do not enable paid resources without approval. Configure health path `/health`.
3. Wait for the service to be live and copy its service URL. In Render service settings get its deploy hook. Treat the hook as a password; never paste it into chat or commit it. If a hook has been exposed, regenerate it.
4. GitHub Settings → Environments → create/select `production`. Set:
   - Environment secret: `RENDER_DEPLOY_HOOK` = the full deploy hook URL.
   - Environment variable: `RENDER_SERVICE_URL` = https://your-service.onrender.com (no dashboard path).
   - Environment variable: `DEPLOY_ENABLED` = true.
5. Restrict deployment branches to production. For this public personal practice repository, configure required reviewers if the option is available. The solo demo may designate the owner and allow self-review of deployment; this is a manual release control, not independent review. With an actual reviewer, prevent self-review and use their approval.
6. Run the workflow manually from production after setup or through the normal release PR. Approve the environment deployment when GitHub pauses. CD will send the verified immutable image digest to the Render hook and poll `/version` to distinguish the new release from the old one.

If Render, plan availability, GitHub package or reviewer configuration differs, stop to inspect the error; don't bypass or fabricate approvals.

## 5 — Demonstrate a real change

```powershell
git switch dev
git pull origin dev
git switch -c feature/demo-material-validation
# Make a harmless visible dashboard heading or documentation change in VS Code.
git status
git add app/templates/dashboard.html
git commit -m "feat: improve inventory dashboard heading"
git push -u origin feature/demo-material-validation
```

In GitHub Pull requests → New pull request:
- base **dev**, compare **feature/demo-material-validation**. Request a real review if available. Open PR, inspect CI and Verification, then merge when checks pass.
- base **test**, compare **dev**. Repeat.
- base **production**, compare **test**. Repeat. The CD job runs only after production merge; follow the production environment approval and live verification.

Do not approve your own PR or imply a reviewer approved when nobody did.

## 6 — Demonstrate a failure (optional, only on isolated feature branch)

Temporarily change an isolated test expectation to a wrong value. Commit/push to the demo feature branch; inspect the failed Pytest step and skipped dependent job. Correct the expectation; push again and confirm green. Never merge or deploy the deliberately broken commit.

## 7 — Rollback

If a deployment is unhealthy, inspect Render logs and the workflow's failed step. Use a prior known-good Render deployment via its rollback controls if available, or redeploy the previous verified GHCR digest through the service. Verify health and version after rollback. Revert the bad source changes through a controlled PR flow so Git and runtime are reconciled. Rollback here is a manual procedure, not an automated YAML job.
