# Task lifecycle

1. Planned â€” record goal, exclusions, acceptance criteria, risk and verification plan in the issue.
2. In progress â€” inspect current files and branch. Assign one implementer per change. Use parallel work only when authorized and useful. Give each worker separate file ownership and a branch or worktree.
3. Verification â€” integrate changes, run the full suite and map results to criteria.
4. Awaiting review â€” a separate human or fresh agent examines the actual diff against requirements, tests, security and regression risks. Record findings and reviewed commit. Without independent review stay here.
5. Done â€” resolve blocking findings, repeat verification and review affected changes. Apply the [checklist](definition-of-done.md).

If blocked, record the missing decision or permission and continue independent work. Before handoff record branch, commit, pending edits, checks, risks and next action in the issue or PR. On resume reread the shared rules and compare this record with git status and history.
