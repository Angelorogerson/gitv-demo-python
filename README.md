**gitv-demo-python**

Test data for GitV. This small package **intentionally uses outdated dependencies with known vulnerabilities**. Do not use it.

| Dependency | Version | Kind |
|---|---|---|
| requests | 2.25.1 | direct, production |
| urllib3 | 1.26.18 (pinned via `constraint-dependencies`) | indirect, production |
| idna | 2.10 | indirect, production |
| black | 22.3.0 | direct, development |

The tag `baseline` marks the vulnerable state. GitV's nightly loop resets the repository to it.

Dependabot security updates are disabled on purpose: fixing the vulnerabilities is GitV's job.

Run: `uv sync && uv run pytest`
