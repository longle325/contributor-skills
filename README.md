# OSS Contributor Skills for OpenCode

A suite of 7 composable skills that transform [OpenCode](https://opencode.ai) into an autonomous open-source contributor — with human gates, AI disclosure, and project convention compliance built in.

> **Platform support**: GitHub only. These skills use the `gh` CLI for all GitHub interactions. GitLab and Bitbucket are not currently supported — contributions to add support are welcome.

## Why This Exists

AI agents can write code, but contributing to open-source projects requires more than code — it requires understanding project conventions, respecting maintainer time, disclosing AI usage, and knowing when to stop. This skill pack encodes those practices into a repeatable pipeline.

**Guiding principle**: The human is always in control. The agent prepares, the human decides.

## Skills

| Skill | Purpose | Trigger |
|-------|---------|---------|
| `oss-discover` | Find & score issues for contribution | "find issues", "good first issue" |
| `oss-onboard` | Clone repo, extract conventions, localize issue | "onboard repo", "understand codebase" |
| `oss-implement` | Implement fix/feature with verification loop | "implement fix", "write the code" |
| `oss-submit` | Create PR with AI disclosure, human review | "submit PR", "create pull request" |
| `oss-review` | Handle PR review feedback | "address review", "review comments" |
| `oss-maintain` | Rebase, resolve conflicts, update stale PRs | "rebase branch", "resolve conflicts" |
| `oss-conduct` | Orchestrate the full pipeline | "contribute to open source" |

## Pipeline

```
oss-discover → oss-onboard → oss-implement → oss-submit → oss-review
                                                       ↘ oss-maintain

oss-conduct orchestrates all of the above
```

**Human gates** (non-negotiable pauses for human approval):
- **Gate 1**: After discover — human picks which issue to work on
- **Gate 2**: Before submit — human reviews the full diff + PR description
- **Gate 3**: Before each review response — human approves proposed replies

## Artifacts

Skills communicate via YAML/Markdown files in `.oss/`:

| Artifact | Producer | Consumer |
|----------|----------|----------|
| `issue-candidate.yml` | oss-discover | oss-onboard, oss-conduct |
| `repo-context.yml` | oss-onboard | oss-implement, oss-conduct |
| `change-summary.md` | oss-implement | oss-submit, oss-conduct |
| `pr-record.yml` | oss-submit | oss-review, oss-maintain, oss-conduct |
| `review-response.md` | oss-review | oss-conduct |
| `maintenance-log.md` | oss-maintain | oss-conduct |

## Installation

### Option 1: Copy to OpenCode skills directory

```bash
# Install all skills
cp -r skills/* ~/.config/opencode/skills/

# Or install individual skills
cp -r skills/oss-discover ~/.config/opencode/skills/
```

### Option 2: Configure via oh-my-openagent.json

Add skill paths to your `~/.config/opencode/oh-my-openagent.json`:

```jsonc
{
  "skills": {
    "sources": [
      { "path": "/path/to/oss-contributor-skills/skills", "recursive": true }
    ]
  }
}
```

### Verify installation

In OpenCode, invoke any skill:

```
/oss-discover facebook/react
```

If the skill loads, installation succeeded.

## Usage

### Full pipeline (recommended)

```
/oss-conduct owner/repo
```

This runs the complete pipeline: discover → onboard → implement → submit, with human gates at each decision point.

### Individual skills

```bash
# Find issues to work on
/oss-discover vercel/next.js --labels bug,good-first-issue --limit 10

# Onboard to a specific repo + issue
/oss-onboard facebook/react --issue-number 12345

# Implement changes (after onboarding)
/oss-implement --issue-number 12345

# Submit a PR
/oss-submit --draft

# Handle review feedback
/oss-review --pr-number 42

# Rebase a stale PR
/oss-maintain --pr-number 42
```

## Safety Guardrails

These 10 rules are enforced across all skills:

1. Never auto-merge a PR
2. Always attribute AI assistance
3. Never duplicate existing PRs
4. Always check AI contribution policy
5. Never push to main/master of upstream
6. Never include secrets or credentials
7. Never submit without passing all verification
8. Always ensure the contributor can explain every line
9. Never respond to reviews defensively
10. Always use `--force-with-lease` instead of `--force`

## Requirements

- [OpenCode](https://opencode.ai) with [oh-my-openagent](https://github.com/code-yeongyu/oh-my-openagent) plugin
- [GitHub CLI](https://cli.github.com/) (`gh`) — installed and authenticated
- Git — installed and configured
- Python 3.8+ with PyYAML (for schema validation: `pip install pyyaml`)

## Architecture Decisions

### Why human gates?

From research: the #1 social failure mode for AI contributors is "slop PRs" — low-quality, unsolicited contributions that waste maintainer time. Projects like [obra/superpowers](https://github.com/obra/superpowers) report a 94% PR rejection rate, almost entirely from agents that didn't follow guidelines. Human gates prevent this.

### Why artifact-based communication?

Skills communicate through files (`.oss/`), not conversation context. This means:
- Skills can be run independently or as a pipeline
- The pipeline can be resumed from any stage
- Artifacts serve as audit trails
- No cross-repo context bleeding between skills

### Why `gh` CLI instead of GitHub MCP?

The `gh` CLI is universally available, well-documented, and handles authentication, rate limiting, and fork management natively. It's a simpler dependency than an MCP server and works in more environments.

## Contributing

Contributions are welcome! Please read the skills carefully before suggesting changes — each skill's instructions are precisely tuned for agent behavior, and even small wording changes can affect how the agent interprets them.

## License

MIT
