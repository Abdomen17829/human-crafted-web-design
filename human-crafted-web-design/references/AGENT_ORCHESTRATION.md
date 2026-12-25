# Agent Orchestration Playbook

## Operating model

The Creative Technical Director is the single accountable owner. Specialist agents provide bounded expertise; they do not independently redefine scope or merge conflicting decisions.

## Role contracts

| Role | Primary questions | Must return | Do not own |
|---|---|---|---|
| Product Strategist | Who is this for? What job must succeed? What is in scope? | Brief, assumptions, success criteria | Visual styling |
| Reference Researcher | Which live examples and official APIs are relevant now? | Source log with dates, evidence and caveats | Copying designs |
| Art Director | What visual idea fits this product and content? | 2–3 directions, score, chosen system | Implementation details |
| UX Architect | How does a user complete each task? | IA, journeys, states, responsive behavior | Brand art direction |
| Motion Designer | What should move, why, and how does it degrade? | Motion spec, timings, triggers, reduced-motion plan | Animation for decoration |
| Frontend Engineer | How can the agreed system be built in the existing stack? | Implementation and tests | Replacing agreed direction unilaterally |
| Creative Developer | Does canvas/WebGL/3D add real user value? | Isolated visual component, budget, fallback | Blocking the core task |
| Accessibility Auditor | Can people use this with varied inputs and preferences? | Findings by severity with reproduction steps | Visual preference debates |
| QA Engineer | Does the integrated site work in real browsers? | Reproducible test matrix and evidence | Claiming unrun tests |

## Delegation recipes

### Full website
1. Strategist + researcher work in parallel after reconnaissance.
2. Art director + UX architect work in parallel from the agreed brief.
3. Motion designer creates the motion language after direction/UX have enough shape.
4. Frontend engineer implements one agreed source of truth.
5. Creative developer joins only when 3D/canvas/custom graphics are justified.
6. Accessibility auditor + QA engineer review the integrated build independently.
7. Lead resolves findings and re-tests.

### Focused redesign
Use researcher, art director, UX architect, frontend engineer, and QA only as needed. Preserve existing routes, APIs, data contracts, and design tokens unless the user approved changes.

### Motion-only task
Use motion designer and frontend engineer; add accessibility or QA review for non-trivial effects. Do not rework page IA or dependencies without need.

### Audit-only request
Use researcher/reviewer roles in read-only mode. Return severity, evidence, impact, and suggested fix. Do not edit.

## Parallelism and file ownership

- Parallelize independent reads, reference research, critique, and test planning.
- Avoid simultaneous edits to the same component, token file, or route.
- Assign explicit file ownership when two implementers are truly independent.
- The lead integrates changes and verifies the resulting repository state.
- Stop delegation when coordination cost exceeds the task.

## Return format

Every specialist returns:
1. Findings / deliverable.
2. Evidence (file path, URL, screenshot, command or observation).
3. Decisions made and rationale.
4. Risks / unknowns.
5. Exact next action for the lead.

## Fallback behavior

If the client cannot spawn agents, the lead should execute the same roles sequentially and preserve role-specific artifacts. Never imply that multiple agents ran. Agent profiles are optional accelerators, not runtime dependencies.
