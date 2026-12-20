# agent-harness-template
Universal AI-native development foundation for Claude Code and OpenAI Codex.

## Start a project

1. Choose **Use this template** on GitHub. Record the source revision and rename this README for the project.
2. Replace the owner in .github/CODEOWNERS before inviting contributors. Configure branch rules requiring the verify job and independent review where supported.
3. Read [AGENTS.md](AGENTS.md), [setup](docs/development.md) and [security](SECURITY.md). Configure sandbox permissions in each agent client.
4. Complete the [brief](docs/product.md), [constraints](docs/constraints.md) and [architecture](docs/architecture.md) with the owner. Obtain approval before product implementation.
5. Run `python scripts/verify.py` and follow [contribution rules](CONTRIBUTING.md).

CI checks the foundation only. No product dependencies, deployment credentials or production workflows are included.
