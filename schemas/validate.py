#!/usr/bin/env python3
"""
Validate .oss/ artifact files against expected schemas.
Usage: python validate.py [artifact_dir]
Default artifact_dir: .oss/
"""

import sys
import os
import yaml
from pathlib import Path

SCHEMAS = {
    "issue-candidate.yml": {
        "required_fields": ["schema_version", "generated_at", "repository", "candidates"],
        "candidate_fields": ["issue_number", "title", "url", "labels", "score", "category", "scope_estimate", "ai_contribution_policy", "triage_notes", "human_selected"],
        "score_fields": ["feasibility", "clarity", "ai_policy_compatible", "staleness", "existing_prs", "overall"],
        "policy_fields": ["found", "source", "stance", "requirements"],
    },
    "repo-context.yml": {
        "required_fields": ["schema_version", "generated_at", "repository", "issue_number", "branch", "clone_path", "architecture", "conventions", "ai_policy"],
        "architecture_fields": ["language", "test_runner", "build_command", "test_command"],
        "convention_fields": ["commit_style", "requires_tests"],
        "ai_policy_fields": ["stance", "disclosure_required"],
    },
    "pr-record.yml": {
        "required_fields": ["schema_version", "generated_at", "repository", "pr"],
        "pr_fields": ["number", "url", "branch", "base", "head", "status", "draft", "human_approved", "ai_disclosure"],
    },
}

def validate_artifact(name, data):
    errors = []
    schema = SCHEMAS.get(name)
    if not schema:
        errors.append(f"Unknown artifact type: {name}")
        return errors

    for field in schema.get("required_fields", []):
        if field not in data:
            errors.append(f"Missing required field: {field}")

    if name == "issue-candidate.yml" and "candidates" in data:
        for i, candidate in enumerate(data["candidates"]):
            for field in schema["candidate_fields"]:
                if field not in candidate:
                    errors.append(f"Candidate {i}: missing field: {field}")
            if "score" in candidate:
                for field in schema["score_fields"]:
                    if field not in candidate["score"]:
                        errors.append(f"Candidate {i}.score: missing field: {field}")
                for field in ["feasibility", "clarity", "ai_policy_compatible", "staleness", "existing_prs", "overall"]:
                    if field in candidate["score"]:
                        val = candidate["score"][field]
                        if not (0.0 <= val <= 1.0):
                            errors.append(f"Candidate {i}.score.{field}: value {val} not in [0.0, 1.0]")
            if "ai_contribution_policy" in candidate:
                for field in schema["policy_fields"]:
                    if field not in candidate["ai_contribution_policy"]:
                        errors.append(f"Candidate {i}.ai_contribution_policy: missing field: {field}")
                if "stance" in candidate["ai_contribution_policy"]:
                    stance = candidate["ai_contribution_policy"]["stance"]
                    if stance not in ("prohibitive", "pragmatic", "permissive", "unknown"):
                        errors.append(f"Candidate {i}.ai_contribution_policy.stance: invalid value: {stance}")

    if name == "repo-context.yml" and "architecture" in data:
        for field in schema["architecture_fields"]:
            if field not in data["architecture"]:
                errors.append(f"architecture: missing field: {field}")

    if name == "pr-record.yml" and "pr" in data:
        for field in schema["pr_fields"]:
            if field not in data["pr"]:
                errors.append(f"pr: missing field: {field}")

    return errors


def main():
    artifact_dir = sys.argv[1] if len(sys.argv) > 1 else ".oss/"
    artifact_path = Path(artifact_dir)

    if not artifact_path.exists():
        print(f"Artifact directory not found: {artifact_dir}")
        sys.exit(1)

    all_errors = {}
    all_passed = True

    for name, schema in SCHEMAS.items():
        filepath = artifact_path / name
        if not filepath.exists():
            print(f"  SKIP {name} (not found)")
            continue

        with open(filepath) as f:
            try:
                data = yaml.safe_load(f)
            except yaml.YAMLError as e:
                all_errors[name] = [f"Invalid YAML: {e}"]
                all_passed = False
                continue

        errors = validate_artifact(name, data)
        if errors:
            all_errors[name] = errors
            all_passed = False
            print(f"  FAIL {name}: {len(errors)} error(s)")
            for err in errors:
                print(f"    - {err}")
        else:
            print(f"  PASS {name}")

    for md_name in ["change-summary.md", "review-response.md", "maintenance-log.md"]:
        filepath = artifact_path / md_name
        if filepath.exists():
            content = filepath.read_text()
            if len(content.strip()) > 0:
                print(f"  PASS {md_name} (exists, non-empty)")
            else:
                print(f"  FAIL {md_name} (empty)")
                all_passed = False
        else:
            print(f"  SKIP {md_name} (not found)")

    if all_passed:
        print("\nAll validations passed!")
        sys.exit(0)
    else:
        print(f"\nValidation failed with errors in {len(all_errors)} artifact(s)")
        sys.exit(1)


if __name__ == "__main__":
    main()
