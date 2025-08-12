#!/bin/bash
# File Organization Validation Script
# Verifies all files are properly placed according to project standards

echo "🔍 Multi-Agent Copilot - File Organization Validation"
echo "===================================================="

# Define expected locations
SCRIPTS_DIR="scripts"
GITHUB_DIR=".github"
TEMPLATES_DIR=".github/templates"

# Colors for output
GREEN='\033[0;32m'
RED='\033[0;31m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Validation counters
PASSED=0
FAILED=0

# Helper function to check file existence
check_file() {
    local file=$1
    local description=$2
    
    if [[ -f "$file" ]]; then
        echo -e "${GREEN}✓${NC} $description: $file"
        ((PASSED++))
    else
        echo -e "${RED}✗${NC} $description: $file (NOT FOUND)"
        ((FAILED++))
    fi
}

# Helper function to check directory
check_dir() {
    local dir=$1
    local description=$2
    
    if [[ -d "$dir" ]]; then
        echo -e "${GREEN}✓${NC} $description: $dir/"
        ((PASSED++))
    else
        echo -e "${RED}✗${NC} $description: $dir/ (NOT FOUND)"
        ((FAILED++))
    fi
}

echo ""
echo "📁 Directory Structure Validation"
echo "--------------------------------"

# Check main directories
check_dir "$SCRIPTS_DIR" "Scripts directory"
check_dir "$GITHUB_DIR" "GitHub directory"
check_dir "$TEMPLATES_DIR" "Templates directory"

echo ""
echo "🔧 Core Script Files"
echo "-------------------"

# Check essential scripts
check_file "$SCRIPTS_DIR/wireframe_standards.md" "Wireframe standards"
check_file "$SCRIPTS_DIR/validate-wireframes.sh" "Main validation script"
check_file "$SCRIPTS_DIR/wireframe_tools.py" "Python validation tools"
check_file "$SCRIPTS_DIR/fix_md_tables.py" "Table formatting script"
check_file "$SCRIPTS_DIR/start-all-mcp.sh" "MCP server starter"

echo ""
echo "🎣 Git Hooks"
echo "------------"

check_dir "$SCRIPTS_DIR/git-hooks" "Git hooks directory"
check_file "$SCRIPTS_DIR/git-hooks/pre-commit-wireframe-check" "Pre-commit hook"

echo ""
echo "📚 Documentation Files"
echo "---------------------"

# Check GitHub documentation
check_file "$GITHUB_DIR/README.md" "GitHub directory docs"
check_file "$GITHUB_DIR/copilot-usage.md" "Copilot usage guidelines"
check_file "$GITHUB_DIR/Seed.md" "Project seed documentation"

# Check templates
check_file "$TEMPLATES_DIR/ASCII_TABLE_ALIGNMENT_GUIDELINES.md" "Table alignment guidelines"
check_file "$TEMPLATES_DIR/TABLE_ALIGNMENT_IMPLEMENTATION.md" "Table alignment implementation"
check_file "$TEMPLATES_DIR/WIREFRAME_VALIDATION_IMPLEMENTATION.md" "Wireframe validation docs"

echo ""
echo "🧹 Root Directory Cleanliness"
echo "-----------------------------"

# Check for files that shouldn't be in root
ROOT_VIOLATIONS=()

# Look for loose scripts
for file in *.sh *.py; do
    if [[ -f "$file" ]] && [[ "$file" != "README.md" ]]; then
        ROOT_VIOLATIONS+=("$file")
    fi
done 2>/dev/null

# Look for misplaced docs (except main README)
for file in wireframe_standards.md TABLE_ALIGNMENT_IMPLEMENTATION.md WIREFRAME_VALIDATION_IMPLEMENTATION.md; do
    if [[ -f "$file" ]]; then
        ROOT_VIOLATIONS+=("$file")
    fi
done

if [[ ${#ROOT_VIOLATIONS[@]} -eq 0 ]]; then
    echo -e "${GREEN}✓${NC} Root directory is clean (only README.md present)"
    ((PASSED++))
else
    echo -e "${RED}✗${NC} Found ${#ROOT_VIOLATIONS[@]} misplaced files in root:"
    for violation in "${ROOT_VIOLATIONS[@]}"; do
        echo -e "  ${RED}•${NC} $violation"
    done
    ((FAILED++))
fi

echo ""
echo "📊 Validation Summary"
echo "===================="

TOTAL=$((PASSED + FAILED))
PASS_RATE=$((PASSED * 100 / TOTAL))

echo "Total checks: $TOTAL"
echo -e "Passed: ${GREEN}$PASSED${NC}"
echo -e "Failed: ${RED}$FAILED${NC}"
echo "Pass rate: $PASS_RATE%"

echo ""
if [[ $FAILED -eq 0 ]]; then
    echo -e "${GREEN}🎉 All validation checks passed! File organization is correct.${NC}"
    exit 0
else
    echo -e "${YELLOW}⚠️  $FAILED validation check(s) failed. Please review the organization.${NC}"
    exit 1
fi
