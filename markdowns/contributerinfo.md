# Contributing Guidelines

We love your input! We want to make contributing to Project Nexus as easy and transparent as possible, whether it's:

* Reporting a critical software bug
* Discussing the current state of the code
* Submitting a new feature fix
* Proposing major architectural updates

## 🛠️ Code Submission Process

Please follow this checklist before opening a Pull Request (PR):

### 1. Branch Naming Rules
* Use `feature/your-feature-name` for adding new functional elements.
* Use `bugfix/issue-ticket-id` for fixing broken code.

### 2. Linting and Testing
Ensure all testing pipelines pass natively before requesting review cycles.
```bash
# Run local code linters
npm run lint

# Execute unit and integration tests
npm test
```

### 3. Review Commit History
* Write clean, atomic commit messages using standard conventional formatting.
* Avoid combining multiple unrelated fixes into a single commit block.

## 🐛 How to Report a Bug

When filing a new issue, utilize our standard bug tracking template and explicitly include:
1. **A clear overview** outlining the unexpected behavior.
2. **Step-by-step instructions** to accurately reproduce the problem.
3. **Your environment runtime variables** (e.g., Node version, OS, browser flavor).

---
*Thank you for supporting the open-source lifecycle of Project Nexus!*
