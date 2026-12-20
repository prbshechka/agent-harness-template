# Verification

Run `python scripts/verify.py` locally and in CI. It checks required files, the Claude import and simple relative Markdown links. It cannot verify product behavior or runner isolation.

When adding a stack, extend this entry point with formatting, lint, static checks, tests, security checks and build as applicable. Propagate failures. Test logic in isolation, boundaries through integration tests and critical journeys end to end. Add regression cases for defects. Use deterministic fixtures without production credentials.

Keep deployment disabled until a target, scoped identity, approval gate, smoke checks and rollback procedure are approved.
