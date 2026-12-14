# Day18 – Activity 1: GitHub Actions CI Workflow

## Objective

Implement a Continuous Integration (CI) workflow using GitHub Actions that automatically runs code linting and automated tests whenever a pull request is opened or updated.

## Technologies Used

- Python 3.11
- GitHub Actions
- Ruff – Python linting
- Pytest – Automated testing
- Ubuntu Latest – GitHub-hosted runner

## Workflow Configuration

Workflow file: `.github/workflows/ci.yml`

### Trigger

The workflow uses the `pull_request` event targeting the `main` branch.

### Job

The `lint-and-test` job executes on an Ubuntu runner.

### Execution Steps

1. Checkout repository source code.
2. Set up Python 3.11.
3. Install project dependencies.
4. Run Ruff to identify code quality issues.
5. Run Pytest to execute automated tests.

## Expected Result

- The workflow starts automatically when a pull request targets `main`.
- Linting and automated tests execute on GitHub Actions.
- A successful workflow indicates that all configured checks passed.
- Failed checks help identify issues before merging changes.

## Local Verification

- Ruff linting: Passed.
- Pytest: 2 tests passed.

## Learning Outcome

Understand GitHub Actions workflows, triggers, jobs, runners, steps, and automated CI execution.