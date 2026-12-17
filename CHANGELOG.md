# Changelog

All notable changes to k8s-ready-check are documented here.

## [0.2.0] - 2026-12-17

### Added

- Rolling-update check: warns when a Deployment does not set `strategy.rollingUpdate.maxUnavailable`
- Termination-grace check: warns when `terminationGracePeriodSeconds` is missing or invalid, with tuning notes in the README
- `--output json` machine-readable mode with per-resource findings and a summary
- PodDisruptionBudget coverage check, matched by selector across all input files
- ServiceAccount check: warns when a workload uses the default service account
- `--ignore` flag to skip named checks, repeatable and comma-separated
- README check examples with bad and good YAML for every check

## [0.1.0] - 2026-09-30

Initial release: package code, tests, and CI.
