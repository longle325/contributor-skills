#!/usr/bin/env bash
set -euo pipefail

SCHEMAS_DIR="$(cd "$(dirname "$0")/../../schemas" && pwd)"
FIXTURES_DIR="$(cd "$(dirname "$0")/../fixtures" && pwd)"

echo "=== Schema Validation with Fixtures ==="

python3 "$SCHEMAS_DIR/validate.py" "$FIXTURES_DIR"

echo ""
echo "=== Fixture File Checks ==="

for f in issue-candidate.yml repo-context.yml pr-record.yml; do
    if [ -f "$FIXTURES_DIR/$f" ]; then
        echo "  PASS $f exists"
    else
        echo "  FAIL $f missing"
        exit 1
    fi
done

echo ""
echo "All integration checks passed!"
