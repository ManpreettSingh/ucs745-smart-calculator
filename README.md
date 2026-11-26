# Smart Calculator CLI (`ucs745-smart-calculator`)

A lightweight Python command-line calculator built for **UCS 745: Cloud and DevOps (Lab Assignment)** to demonstrate distributed version control workflows with Git and GitHub, including branching, merging, remote synchronization, and manual merge conflict resolution.

## Features
- Core arithmetic operations: addition, subtraction, multiplication, and division
- Configurable decimal precision rounding (`precision` parameter in `divide` and `format_result`)
- Audit-ready timestamped output formatting (`[HH:MM:SS]`) and strict zero-division guard
- Comprehensive `unittest` verification suite

## Git Workflow & Intentional Merge Conflict
1. Initialized on `main` with `git init` and pushed to GitHub (`git push -u origin main`).
2. Synchronized remote `CHANGELOG.md` update using `git pull origin main`.
3. Created two parallel branches from `main` modifying `divide()` and `format_result()` in `calculator.py`:
   - `feature/precision-rounding`
   - `feature/audit-logging`
4. Merged `feature/precision-rounding` into `main` cleanly (`--no-ff`).
5. Attempted `git merge feature/audit-logging`, producing a merge conflict in `calculator.py`.
6. Resolved the conflict manually by combining decimal precision and audit timestamping, verified with unit tests, and committed the merge to `main`.

## Usage
```bash
python calculator.py
python -m unittest -v test_calculator.py
```
