---
name: factory-verify
description: "Verify software changes on the requested path with focused checks. For refactors compare the entire affected area before and after to catch displaced complexity."
---

# Factory · Run the feedback loop

Adapted from Dex Horthy’s Factory talk on fast checks, agents testing their work and project-specific verification. Use the existing test setup and permission boundaries.

- Start with the narrowest observable failure or acceptance example. For a bug, reproduce before editing when possible. For new behavior, exercise a realistic negative control when useful. Keep the expected outcome independent of the implementation. A passing build alone cannot establish behavior.
- Find the project’s actual test, type, lint and CI commands. Run the cheapest relevant check first. Use an existing focused test for a regression, or add a small fixture when a concrete failure would otherwise recur unseen. Test an output that can look right while being wrong, such as a balanced statement with missing rows. Never weaken a check just to pass.
- Exercise the normal entry point in a safe environment. For UI work, operate the changed control, verify the resulting state after navigation or reload, and inspect relevant screen sizes. For services, verify status, response and saved state. For exports, reopen in a consumer and inspect the contents. For mobile, run the target or simulator and distinguish device-only behavior. Use REA for permitted local artifact inspection or controlled replay when it answers a concrete question. A recorded trace only establishes what the check observed.
- On failure, isolate the first divergence, change the smallest cause, rerun the failing path and cover the nearest affected neighbor. After two ineffective attempts at the same symptom, change the diagnostic approach. Continue safe independent work. On an uncertain external effect, read back state before any retry. No automatic external actions follow from this loop.
- Retain the smallest reproducible evidence in the project’s established test location when the task warrants it. Keep disposable fixtures and sensitive logs out of the repo. Hand off the executed command or user action, observed outcome and any unexercised environment to review. Respect a request for read-only review or a specific test limit.

## Keep tests tied to risk

Treat reviewer suggestions as hypotheses. Check the smallest relevant example, reachable code path or documented contract before acting. Reuse coverage and add tests only for distinct behavior, meaningful failure modes or required checks. Avoid duplicating the same assertion across layers without a separate reason. Preserve existing safeguards and run mandatory project checks. If a failure persists, diagnose it directly. A focused repair and rerun does not require another general review.

## Measure simplification across the change

For substantive refactors, capture a baseline before editing. Include every affected owner, new helper, moved file and deleted implementation in the comparison. Use the same revision scope, counting rules and existing tools on both sides. Separate tests, generated code and unrelated changes. Disclose missing or mixed baselines.

Compare total code, decisions, peak complexity, threshold violations, dependencies and mutable state where measurable. Apply the project's limits. Check added abstractions against responsibilities removed. A smaller largest file alone proves little. Check the first representative change before repeating it. For example, splitting one file into six while adding code and retaining the same decisions fails a simplification goal. If the expected improvement is missing, narrow or rework your own change before copying the pattern. Reuse this evidence in the final review. For a justified increase, name the benefit and verify it directly. Keep routine edits lightweight.

If a correction becomes a guard, show it rejecting the known bad behavior and accepting a legitimate neighbor. For ordering failures, replay a short action sequence through the existing driver and retain the failing prefix.
