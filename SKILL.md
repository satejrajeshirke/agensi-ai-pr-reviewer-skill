---
name: ai-pr-reviewer
description: Review pull request diffs for security risks, hardcoded secrets, bare excepts, and code quality issues with actionable inline feedback.
---

# AI PR Reviewer Skill

Use this skill when a user asks to review a pull request, git diff, or code patch.

## Workflow
1. **Run Static Diff Scan**: Execute `python scripts/review_diff.py --diff "<diff_text>"` to flag deterministic security and quality findings.
2. **Deep Review**: Inspect surrounding context for logic bugs, missing edge-case guards, and test coverage gaps.
3. **Summarize**: Present findings grouped by severity (`high`, `medium`, `low`) with concrete fix suggestions.
