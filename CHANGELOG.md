# Changelog

All notable changes to Fastix will be documented in this file.

## [0.2.1] - 2026-04-08

### Added
- **Release guide** — documented local release and PyPI publish steps for maintainers.
- **CLI smoke coverage** — added tests for core non-interactive CLI commands.

### Changed
- **Repository links** — updated package metadata, badges, and generated README attribution to the live GitHub repository.
- **Version bumped to 0.2.1** for the metadata and documentation release.

### Fixed
- **Unsupported Snowflake option removed** — Fastix no longer advertises a database backend that is not wired into the current module registry.

## [0.2.0] - 2026-04-01

### Added
- **Logging module** — built-in [fastapi-api-logger](https://pypi.org/project/fastapi-api-logger/) integration with structured JSON logs, request ID tracking, sensitive field masking, web dashboard, and async non-blocking writes. Enabled by default for all new projects.
- **Deep health checks** — `/health/ready` readiness probe endpoint alongside the existing `/health` liveness probe.
- **Configurable CORS** — origins, methods, and headers now loaded from environment variables via Pydantic Settings instead of hardcoded `allow_origins=["*"]`.
- **Expanded settings** — generated `Settings` class now includes `debug`, `environment`, `secret_key`, `cors_origins`, `cors_methods`, `cors_headers`, `allowed_hosts`, and all logging configuration.
- **`--logging` CLI flag** — choose logging backend (`api_logger` or `none`) during `fastix init`.
- **Interactive logging prompt** — logging backend selection in the wizard.
- **Improved generated READMEs** — complete getting started guide, project structure tree, architecture table, API endpoint reference, and environment variable documentation.
- **CHANGELOG.md** — this file.

### Changed
- **Version bumped to 0.2.0** reflecting new features and breaking template changes.
- **PyPI metadata overhaul** — expanded keywords (40+), additional classifiers, better description for search engine discoverability.
- **README.md rewritten** — comprehensive documentation with feature matrix, comparison tables, quick start guide, and badges.
- **Development Status** upgraded from Alpha to Beta.

### Fixed
- **CORS security** — replaced hardcoded `allow_origins=["*"]` with configurable settings in all generated projects.
- **Jinja2 Environment recreation** — `_render_string()` no longer creates a new `Environment` on every call.
- **`import re` placement** — moved from inside validators to module-level import in `config.py`.

## [0.1.5] - 2026-03-15

### Added
- Initial public release on PyPI.
- Monolith and microservices architecture support.
- 30+ pluggable modules across 11 categories.
- Interactive wizard with questionary.
- Lifecycle commands: `inspect`, `add-module`, `list-modules`.
- Module switching with automatic cleanup.
