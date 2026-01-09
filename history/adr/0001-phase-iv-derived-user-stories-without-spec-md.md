# ADR-0001: Phase IV derived user stories without spec.md

> **Scope**: Document decision clusters, not individual technology choices. Group related decisions that work together.

- **Status:** Accepted
- **Date:** 2026-01-07
- **Feature:** 004-phase4-kubernetes
- **Context:** Phase IV has a detailed implementation plan (`specs/004-phase4-kubernetes/plan.md`) and a high-level specification (`.specify/phase-4-kubernetes.md`) but no `specs/004-phase4-kubernetes/spec.md` with explicit user stories. The `/sp.tasks` workflow and tasks template expects user-story-grouped tasks that support incremental delivery and independent validation. We need a deterministic, reviewable structure for tasks (and later `/sp.implement`) without inventing requirements beyond the plan/spec.

## Decision

We will treat `.specify/phase-4-kubernetes.md` as the Phase IV “spec source” and organize `specs/004-phase4-kubernetes/tasks.md` into **derived user stories** (US1..US8) mapped to the Phase IV deliverables:

- **US1**: Local Kubernetes environment ready (Minikube/kubectl/Helm)
- **US2**: AI-generated Dockerfiles for frontend/backend
- **US3**: Images built and loaded into Minikube
- **US4**: AI-generated raw Kubernetes manifests
- **US5**: Deploy raw manifests + validate end-to-end app functionality
- **US6**: AI-generated Helm chart + Helm deploy/ops
- **US7**: Documentation/ADRs/agent+skill docs
- **US8**: Final validation and cleanup

Each task must:
- Use the strict checklist format `- [ ] T### [P] [US#] ...`
- Include explicit file paths for artifacts to create/modify (e.g., `k8s/*.yaml`, `helm/todo-app/*`), or explicit “output capture” report file paths under `specs/004-phase4-kubernetes/` for command-based validation
- Preserve the Phase IV AI-first constraint: infrastructure artifacts are AI-generated and prompts/results are captured in PHRs

## Consequences

### Positive

- Keeps Phase IV tasks compatible with the existing `/sp.tasks` template expectations and future `/sp.implement` execution.
- Produces independently executable and reviewable increments even without a formal `spec.md`.
- Makes dependencies explicit and supports parallel work (e.g., Dockerfiles vs manifests).
- Reduces drift by clearly stating the “spec source” and the mapping from plan deliverables → derived stories.

### Negative

- The “user story” labels are derived (not stakeholder-authored), which may confuse reviewers unless documented.
- Risk of semantic drift: derived stories might not perfectly match future additions if a Phase IV `spec.md` is later introduced.
- Some work is inherently phase-like (infrastructure) and may feel artificial when expressed as user stories.

## Alternatives Considered

1. **Create a formal `specs/004-phase4-kubernetes/spec.md` with explicit user stories, then regenerate tasks**
   - Pros: canonical story source; clearer product framing.
   - Cons: additional authoring overhead; could block progress; may duplicate plan/spec content.

2. **Keep tasks grouped only by execution phases (no story labels)**
   - Pros: matches infra flow naturally.
   - Cons: deviates from the user-story-oriented tasks template; weaker independent “increment” boundaries.

3. **Group tasks by artifact type (Docker / K8s / Helm / Docs) rather than increments**
   - Pros: straightforward for infra teams.
   - Cons: creates cross-cutting dependencies and makes incremental validation less explicit.

## References

- Feature Spec: `.specify/phase-4-kubernetes.md`
- Implementation Plan: `specs/004-phase4-kubernetes/plan.md`
- Related ADRs: none
- Evaluator Evidence: `history/prompts/004-phase4-kubernetes/006-regenerate-kubernetes-tasks.tasks.prompt.md`
