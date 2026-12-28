# CodeRabbit local review

CodeRabbit CLI can review local changes before they are pushed. Install and
authenticate it once:

```bash
brew install coderabbit
coderabbit auth login
```

Then run:

```bash
make review-staged    # staged and uncommitted changes
make review           # current branch against main
```

Reviews commonly take 7–30+ minutes. Use `CODERABBIT_BASE` and
`CODERABBIT_GATE` to override the defaults (`main`, `major`). The
`.coderabbit.yaml` file is shared with the CodeRabbit GitHub App.

Coding agents can load the `local-review` skill
(`.opencode/skills/local-review/SKILL.md`) for the review-handling policy.
