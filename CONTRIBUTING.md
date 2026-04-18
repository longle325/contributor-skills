# Contributing to OSS Contributor Skills

Thank you for your interest in improving this skill pack! Because these skills shape AI agent behavior, changes require extra care.

## Before You Start

- Read the existing skills thoroughly to understand the design decisions and phrasing
- Each skill's wording is precisely tuned for agent behavior — even small changes can affect how an agent interprets instructions
- The human gates (Gate 1, 2, 3) and safety guardrails are non-negotiable

## Making Changes

### Skill Content Changes

Skills are not prose — they are instructions that shape agent behavior. If you modify skill content:

1. Test the change by running the skill against a real open-source repository
2. Verify the agent still respects all human gates and guardrails
3. Show before/after behavior in your PR description
4. Explain WHY the change improves agent behavior, not just WHAT changed

### Adding a New Skill

New skills should:
- Follow the naming convention `oss-{verb}`
- Include the standard "Shared Conventions" section
- Define clear input (artifacts or arguments) and output (artifact)
- Include the `.oss/` gitignore guidance
- Work both independently AND as part of the `oss-conduct` pipeline
- Have a "pushy" description that ensures reliable triggering

### Artifact Schema Changes

If you modify an artifact schema:
1. Update `schemas/validate.py` to match
2. Add fixture examples in `tests/fixtures/`
3. Update all skills that produce or consume that artifact
4. Consider backward compatibility with `schema_version`

## PR Requirements

- One logical change per PR
- Test the skill against at least one real repository before submitting
- Include in your PR description: what you changed, why, and how you tested it
- If changing skill instructions, describe the behavioral difference you expect

## Code of Conduct

Be respectful to open-source maintainers and communities. These skills exist to make AI-assisted contribution more respectful and professional, not less. Changes that weaken human gates, reduce transparency, or make it easier to submit low-quality PRs will not be accepted.
