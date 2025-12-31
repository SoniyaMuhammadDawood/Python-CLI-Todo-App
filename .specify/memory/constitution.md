<!--
SYNC IMPACT REPORT:
- Version change: N/A → 1.0.0 (initial constitution for CLI To-Do Application)
- Modified principles: N/A (new project)
- Added sections: All principles and governance sections
- Removed sections: N/A
- Templates requiring updates:
  - .specify/templates/plan-template.md: ⚠ pending
  - .specify/templates/spec-template.md: ⚠ pending
  - .specify/templates/tasks-template.md: ⚠ pending
  - .specify/templates/commands/*.toml: ⚠ pending
- Follow-up TODOs:
  - TODO(RATIFICATION_DATE): Set original adoption date
-->

# CLI To-Do Application Constitution

## Core Principles

### Spec-Driven Development
All functionality must originate from written specifications. No implementation decisions may be made outside the defined specs and plans. Specs must be versioned and stored in a /specs/history directory.

### Clean Code & Architecture
Follow SOLID principles where applicable. Keep business logic separate from CLI interaction logic. Use clear naming, small functions, and readable control flow. Avoid premature optimization.

### Deterministic CLI Behavior
The CLI must behave consistently across platforms. All user input must be validated. Errors must be handled gracefully with meaningful messages.

### In-Memory Data Management
Tasks are stored only in memory during runtime. No databases or file persistence are allowed.

### Developer Experience
The project must be easy to set up using UV. The codebase must be easy to understand for junior developers. README.md and QWEN.md are mandatory and must be accurate.

### User Experience
The CLI must provide an interactive menu navigated using arrow keys (↑ ↓) and Enter. Clear visual indicators must be used for task status (Completed / Pending).

## Non-Negotiables

- Python version: 3.13+
- Tooling: UV, Qwen Code, Spec-Kit Plus
- Project structure must include:
  /src
  /specs/history
  README.md
  QWEN.md
  Constitution file

## Governance

This constitution supersedes all other development practices. All functionality must originate from written specifications. Amendments require documentation, approval, and migration plan when applicable. All PRs/reviews must verify compliance with these principles. The CLI To-Do Application must follow spec-driven development methodology throughout planning, implementation, and review.

**Version**: 1.0.0 | **Ratified**: TODO(RATIFICATION_DATE) | **Last Amended**: 2025-12-30
