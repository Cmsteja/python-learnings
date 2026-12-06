# Developer tools — SDE-2/3 learning plan

Focus on diagnosing failures, reproducible builds, and safe delivery. Tick an item after using it on a real or simulated problem.

## Debug effectively

- [ ] Investigate processes, ports, permissions, environment variables, and SSH/agent issues.
- [ ] Use IntelliJ breakpoints, exception tracing, thread dumps, and profiling to establish a root cause.
- [ ] Diagnose SDK/importer/runner settings and Maven dependency conflicts.
- [ ] Trace a failing request through HTTP evidence, correlated logs, metrics, and database plans.

## Build and deliver

- [ ] Resolve Git conflicts and recover mistakes with revert/reflog; understand shared-history risks.
- [ ] Create reproducible builds and useful targeted/integration checks in CI.
- [ ] Run service/database dependencies with Docker Compose; diagnose networking, volumes, and limits.
- [ ] Explain deployment health checks, configuration, rollout, and rollback for your environment.

## Demonstrate it

- [ ] Reproduce a service failure and record symptom → evidence → root cause → fix → verification.
- [ ] Automate a local build/test workflow and verify a Git recovery in a throwaway repo.
- [ ] Test a vault backup restore and your laptop/tablet sync workflow.
- [ ] Record a short Excalidraw-plus-code explanation with readable diagrams.

Reference: [[developer-tools/intellij/intellij-internals|IntelliJ memory settings]].

[Pro Git](https://git-scm.com/book/en/v2) · [IntelliJ help](https://www.jetbrains.com/help/idea/) · [Docker docs](https://docs.docker.com/)

Back: [[index|Learnings]].
