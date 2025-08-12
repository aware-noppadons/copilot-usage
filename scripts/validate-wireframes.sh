#!/bin/bash

# Wireframe Validation Script
# Validates and optionally fixes wireframes to ensure ASCII-only character usage
# Author: Multi-Agent Copilot System
# Version: 1.0.0
# Date: 2025-08-12

set -euo pipefail

# Color codes for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Script configuration
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$SCRIPT_DIR")"
WIREFRAME_STANDARDS_FILE="$PROJECT_ROOT/wireframe_standards.md"
LOG_FILE="$PROJECT_ROOT/wireframe_validation.log"

# Command line options
AUTO_FIX=false
VERBOSE=false
CHECK_ALL=false
TARGET_FILE=""

# Function to check for banned emoticons using grep patterns
check_banned_patterns() {
    local file="$1"
    local line_num="$2"
    local line_content="$3"
    local violations=0
    
    # Use grep to detect Unicode emoticons by their hex patterns
    # This avoids shell interpretation issues
    
    # Common emoticons that cause alignment issues
    if echo "$line_content" | grep -q '[🏠📊📈📉📋⚙️🔍📅✅❌⚠️📧⚡🔄💬📱👤🎫🔒🔓📝📄📁📂💾🖥️📺🖱️⌨️🖨️📞📠💡🔔🔕🔊🔇🎵🎶🎤🎧🎬🎭🎨🎯🎲🎰🃏🎴🀄⭐☀️⛅☁️⛈️🌙💫⭕❗❓❔❕]'; then
        echo "VIOLATION: Line $line_num in $file contains banned emoticon characters"
        ((violations++))
        
        if [[ "$VERBOSE" == true ]]; then
            echo "  Line content: $line_content"
        fi
    fi
    
    return $violations
}

# Function to check markdown table alignment
check_table_alignment() {
    local file="$1"
    local line_num="$2"
    local line_content="$3"
    local violations=0
    
    # Check if this is a markdown table row
    if echo "$line_content" | grep -q '^|.*|$'; then
        # Split the line into columns
        local columns
        IFS='|' read -ra columns <<< "$line_content"
        
        # Remove first and last empty elements (from leading/trailing |)
        if [[ ${#columns[@]} -gt 2 ]]; then
            columns=("${columns[@]:1:${#columns[@]}-2}")
        fi
        
        # Check each column for proper padding
        for i in "${!columns[@]}"; do
            local col="${columns[i]}"
            
            # Check if column has proper padding (space after | and before |)
            if [[ ! "$col" =~ ^\ .*\ $ ]] && [[ ! "$col" =~ ^-+$ ]]; then
                echo "TABLE VIOLATION: Line $line_num in $file - Column $((i+1)) lacks proper padding"
                ((violations++))
                
                if [[ "$VERBOSE" == true ]]; then
                    echo "  Column content: '$col'"
                    echo "  Expected format: ' content ' (with spaces)"
                fi
            fi
            
            # Check for minimum column width (excluding separator rows)
            if [[ ! "$col" =~ ^-+$ ]] && [[ ${#col} -lt 8 ]]; then
                echo "TABLE VIOLATION: Line $line_num in $file - Column $((i+1)) too narrow (${#col} chars, minimum 8)"
                ((violations++))
                
                if [[ "$VERBOSE" == true ]]; then
                    echo "  Column content: '$col'"
                    echo "  Width: ${#col} characters"
                fi
            fi
        done
        
        # Check if table row has consistent column count (would need context from multiple lines)
        # This is a simplified check - a more comprehensive version would track table state
    fi
    
    return $violations
}

# Function to apply emoji replacements
apply_replacements() {
    local line="$1"
    local modified_line="$line"
    
    # Simple sed replacements for common emoticons
    modified_line=$(echo "$modified_line" | sed 's/🏠/[Home]/g')
    modified_line=$(echo "$modified_line" | sed 's/📊/[Dashboard]/g')
    modified_line=$(echo "$modified_line" | sed 's/📈/[Analytics]/g')
    modified_line=$(echo "$modified_line" | sed 's/📉/[Reports]/g')
    modified_line=$(echo "$modified_line" | sed 's/📋/[List]/g')
    modified_line=$(echo "$modified_line" | sed 's/⚙️/[Settings]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔍/[Search]/g')
    modified_line=$(echo "$modified_line" | sed 's/📅/[Calendar]/g')
    modified_line=$(echo "$modified_line" | sed 's/✅/[+]/g')
    modified_line=$(echo "$modified_line" | sed 's/❌/[X]/g')
    modified_line=$(echo "$modified_line" | sed 's/⚠️/[!]/g')
    modified_line=$(echo "$modified_line" | sed 's/📧/[Email]/g')
    modified_line=$(echo "$modified_line" | sed 's/⚡/[Action]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔄/[Refresh]/g')
    modified_line=$(echo "$modified_line" | sed 's/💬/[Chat]/g')
    modified_line=$(echo "$modified_line" | sed 's/📱/[Mobile]/g')
    modified_line=$(echo "$modified_line" | sed 's/👤/[User]/g')
    modified_line=$(echo "$modified_line" | sed 's/🎫/[Ticket]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔒/[Locked]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔓/[Unlocked]/g')
    modified_line=$(echo "$modified_line" | sed 's/📝/[Edit]/g')
    modified_line=$(echo "$modified_line" | sed 's/📄/[Document]/g')
    modified_line=$(echo "$modified_line" | sed 's/📁/[Folder]/g')
    modified_line=$(echo "$modified_line" | sed 's/📂/[Open Folder]/g')
    modified_line=$(echo "$modified_line" | sed 's/💾/[Save]/g')
    modified_line=$(echo "$modified_line" | sed 's/🖥️/[Desktop]/g')
    modified_line=$(echo "$modified_line" | sed 's/📺/[Display]/g')
    modified_line=$(echo "$modified_line" | sed 's/🖱️/[Mouse]/g')
    modified_line=$(echo "$modified_line" | sed 's/⌨️/[Keyboard]/g')
    modified_line=$(echo "$modified_line" | sed 's/🖨️/[Print]/g')
    modified_line=$(echo "$modified_line" | sed 's/📞/[Phone]/g')
    modified_line=$(echo "$modified_line" | sed 's/📠/[Fax]/g')
    modified_line=$(echo "$modified_line" | sed 's/💡/[Idea]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔔/[Notification]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔕/[Silent]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔊/[Volume]/g')
    modified_line=$(echo "$modified_line" | sed 's/🔇/[Mute]/g')
    modified_line=$(echo "$modified_line" | sed 's/⭐/[*]/g')
    modified_line=$(echo "$modified_line" | sed 's/⭕/[O]/g')
    modified_line=$(echo "$modified_line" | sed 's/❗/[!]/g')
    modified_line=$(echo "$modified_line" | sed 's/❓/[?]/g')
    modified_line=$(echo "$modified_line" | sed 's/❔/[?]/g')
    modified_line=$(echo "$modified_line" | sed 's/❕/[!]/g')
    
    echo "$modified_line"
}

# Function to fix markdown table alignment
fix_table_alignment() {
    local line="$1"
    local fixed_line="$line"
    
    # Check if this is a markdown table row
    if echo "$line" | grep -q '^|.*|$'; then
        # Split the line into columns
        local columns
        IFS='|' read -ra columns <<< "$line"
        
        # Remove first and last empty elements (from leading/trailing |)
        if [[ ${#columns[@]} -gt 2 ]]; then
            columns=("${columns[@]:1:${#columns[@]}-2}")
        fi
        
        # Fix each column
        local fixed_columns=()
        for col in "${columns[@]}"; do
            # Remove existing leading/trailing spaces
            local trimmed_col=$(echo "$col" | sed 's/^[[:space:]]*//' | sed 's/[[:space:]]*$//')
            
            # Check if this is a separator row
            if [[ "$trimmed_col" =~ ^-+$ ]] || [[ "$trimmed_col" =~ ^:?-+:?$ ]]; then
                # For separator rows, ensure minimum width and proper alignment markers
                local min_width=8
                local dash_count=${#trimmed_col}
                if [[ $dash_count -lt $min_width ]]; then
                    if [[ "$trimmed_col" =~ ^: ]]; then
                        if [[ "$trimmed_col" =~ :$ ]]; then
                            # Center align
                            trimmed_col=":$(printf "%*s" $((min_width-2)) "" | tr ' ' '-'):"
                        else
                            # Left align
                            trimmed_col=":$(printf "%*s" $((min_width-1)) "" | tr ' ' '-')"
                        fi
                    elif [[ "$trimmed_col" =~ :$ ]]; then
                        # Right align
                        trimmed_col="$(printf "%*s" $((min_width-1)) "" | tr ' ' '-'):"
                    else
                        # Default align
                        trimmed_col="$(printf "%*s" $min_width "" | tr ' ' '-')"
                    fi
                fi
                fixed_columns+=(" $trimmed_col ")
            else
                # For content rows, ensure minimum width and proper padding
                local min_width=8
                local content_length=${#trimmed_col}
                if [[ $content_length -lt $((min_width-2)) ]]; then
                    # Pad to minimum width
                    local padding_needed=$((min_width - content_length - 2))
                    local left_padding=$((padding_needed / 2))
                    local right_padding=$((padding_needed - left_padding))
                    trimmed_col="$trimmed_col$(printf "%*s" $right_padding "")"
                fi
                fixed_columns+=(" $trimmed_col ")
            fi
        done
        
        # Reconstruct the line
        fixed_line="|$(printf "%s|" "${fixed_columns[@]}")"
    fi
    
    echo "$fixed_line"
}

# Function to print usage information
usage() {
    cat << EOF
Usage: $0 [OPTIONS] [FILE]

Validates wireframes for ASCII-only character usage and optionally fixes violations.

OPTIONS:
    -f, --fix           Auto-fix wireframe violations by replacing with ASCII alternatives
    -v, --verbose       Enable verbose output
    -a, --all           Check all markdown files in the project
    -h, --help          Show this help message

ARGUMENTS:
    FILE                Specific file to validate (optional, if not provided checks all wireframes)

EXAMPLES:
    $0                                          # Check all wireframes
    $0 -f                                       # Check and auto-fix all wireframes
    $0 -v path/to/wireframe.md                  # Verbose check of specific file
    $0 --fix --verbose generated_doc/           # Auto-fix all files in directory with verbose output

EXIT CODES:
    0    Success (no violations found or all fixed)
    1    Validation errors found
    2    Script execution error
    3    Invalid arguments
EOF
}

# Function to log messages
log_message() {
    local level="$1"
    local message="$2"
    local timestamp=$(date '+%Y-%m-%d %H:%M:%S')
    
    echo "[$timestamp] [$level] $message" >> "$LOG_FILE"
    
    case "$level" in
        "ERROR")
            echo -e "${RED}ERROR: $message${NC}" >&2
            ;;
        "WARN")
            echo -e "${YELLOW}WARNING: $message${NC}" >&2
            ;;
        "INFO")
            if [[ "$VERBOSE" == true ]]; then
                echo -e "${BLUE}INFO: $message${NC}"
            fi
            ;;
        "SUCCESS")
            echo -e "${GREEN}SUCCESS: $message${NC}"
            ;;
    esac
}

# Function to check if file contains wireframes
is_wireframe_file() {
    local file="$1"
    
    # Check if file contains ASCII wireframes (looking for box drawing characters)
    if grep -q '┌\|┐\|└\|┘\|├\|┤\|┬\|┴\|┼\|─\|│' "$file" 2>/dev/null; then
        return 0
    fi
    
    # Check if file contains wireframe-like structures
    if grep -q '\[.*\].*\[.*\]' "$file" 2>/dev/null; then
        return 0
    fi
    
    # Check for wireframe keywords
    if grep -i -q 'wireframe\|dashboard\|mobile.*view\|desktop.*view' "$file" 2>/dev/null; then
        return 0
    fi
    
    return 1
}

# Function to find all potential wireframe files
find_wireframe_files() {
    local search_dir="$1"
    local files=()
    
    # Find all markdown files
    while IFS= read -r -d '' file; do
        if is_wireframe_file "$file"; then
            files+=("$file")
        fi
    done < <(find "$search_dir" -name "*.md" -type f -print0 2>/dev/null)
    
    printf '%s\n' "${files[@]}"
}

# Function to validate a single file
validate_file() {
    local file="$1"
    local violations=0
    local line_number=0
    local in_code_block=false
    local code_block_type=""
    
    log_message "INFO" "Validating file: $file"
    
    if [[ ! -f "$file" ]]; then
        log_message "ERROR" "File not found: $file"
        return 1
    fi
    
    # Read file line by line
    while IFS= read -r line; do
        ((line_number++))
        
        # Track code blocks
        if [[ "$line" =~ ^\`\`\` ]]; then
            if [[ "$in_code_block" == false ]]; then
                in_code_block=true
                code_block_type=$(echo "$line" | sed 's/```//' | tr -d ' ')
            else
                in_code_block=false
                code_block_type=""
            fi
            continue
        fi
        
        # Check wireframe code blocks for emoticons
        if [[ "$in_code_block" == true ]]; then
            if [[ -z "$code_block_type" || "$code_block_type" == "ascii" || "$code_block_type" == "text" ]]; then
                # Check for banned patterns in wireframe code blocks
                if check_banned_patterns "$file" "$line_number" "$line"; then
                    ((violations++))
                fi
            fi
        fi
        
        # Check markdown tables for alignment (outside of code blocks)
        if [[ "$in_code_block" == false ]]; then
            if check_table_alignment "$file" "$line_number" "$line"; then
                ((violations++))
            fi
        fi
    done < "$file"
    
    if [[ $violations -gt 0 ]]; then
        log_message "ERROR" "Found $violations violations in $file"
        return 1
    else
        log_message "SUCCESS" "No violations found in $file"
        return 0
    fi
}

# Function to fix a single file
fix_file() {
    local file="$1"
    local fixes=0
    local temp_file=$(mktemp)
    local line_number=0
    local in_code_block=false
    local code_block_type=""
    
    log_message "INFO" "Fixing file: $file"
    
    if [[ ! -f "$file" ]]; then
        log_message "ERROR" "File not found: $file"
        rm -f "$temp_file"
        return 1
    fi
    
    # Create backup
    cp "$file" "${file}.backup.$(date +%Y%m%d_%H%M%S)"
    
    # Process file line by line
    while IFS= read -r line; do
        ((line_number++))
        local modified_line="$line"
        
        # Track code blocks
        if [[ "$line" =~ ^\`\`\` ]]; then
            if [[ "$in_code_block" == false ]]; then
                in_code_block=true
                code_block_type=$(echo "$line" | sed 's/```//' | tr -d ' ')
            else
                in_code_block=false
                code_block_type=""
            fi
            echo "$modified_line" >> "$temp_file"
            continue
        fi
        
        # Fix wireframe code blocks for emoticons
        if [[ "$in_code_block" == true ]]; then
            if [[ -z "$code_block_type" || "$code_block_type" == "ascii" || "$code_block_type" == "text" ]]; then
                # Apply emoticon replacements
                local new_line
                new_line=$(apply_replacements "$modified_line")
                
                if [[ "$new_line" != "$modified_line" ]]; then
                    log_message "INFO" "Line $line_number: Applied emoticon replacements"
                    ((fixes++))
                    modified_line="$new_line"
                fi
            fi
        fi
        
        # Fix markdown tables for alignment (outside of code blocks)
        if [[ "$in_code_block" == false ]]; then
            # Apply table alignment fixes
            local table_fixed_line
            table_fixed_line=$(fix_table_alignment "$modified_line")
            
            if [[ "$table_fixed_line" != "$modified_line" ]]; then
                log_message "INFO" "Line $line_number: Applied table alignment fixes"
                ((fixes++))
                modified_line="$table_fixed_line"
            fi
        fi
        
        echo "$modified_line" >> "$temp_file"
    done < "$file"
    
    # Replace original file with fixed version
    if [[ $fixes -gt 0 ]]; then
        mv "$temp_file" "$file"
        log_message "SUCCESS" "Applied $fixes fixes to $file"
    else
        rm -f "$temp_file"
        log_message "INFO" "No fixes needed for $file"
    fi
    
    return 0
}

# Function to validate or fix multiple files
process_files() {
    local files=("$@")
    local total_violations=0
    local total_files=0
    local processed_files=0
    
    total_files=${#files[@]}
    
    if [[ $total_files -eq 0 ]]; then
        log_message "WARN" "No wireframe files found to process"
        return 0
    fi
    
    echo "Processing $total_files wireframe files..."
    
    for file in "${files[@]}"; do
        ((processed_files++))
        echo "[$processed_files/$total_files] Processing: $(basename "$file")"
        
        if [[ "$AUTO_FIX" == true ]]; then
            if fix_file "$file"; then
                # Validate after fixing
                if ! validate_file "$file"; then
                    ((total_violations++))
                fi
            else
                ((total_violations++))
            fi
        else
            if ! validate_file "$file"; then
                ((total_violations++))
            fi
        fi
    done
    
    return $total_violations
}

# Function to check if standards file exists and is up to date
check_standards_file() {
    if [[ ! -f "$WIREFRAME_STANDARDS_FILE" ]]; then
        log_message "WARN" "Wireframe standards file not found: $WIREFRAME_STANDARDS_FILE"
        echo "Consider creating the wireframe standards file for reference."
        return 1
    fi
    
    log_message "INFO" "Using wireframe standards from: $WIREFRAME_STANDARDS_FILE"
    return 0
}

# Function to setup git hooks
setup_git_hooks() {
    local git_dir="$PROJECT_ROOT/.git"
    local hooks_dir="$git_dir/hooks"
    local pre_commit_hook="$hooks_dir/pre-commit"
    
    if [[ ! -d "$git_dir" ]]; then
        log_message "WARN" "Not a git repository, skipping git hooks setup"
        return 1
    fi
    
    if [[ ! -d "$hooks_dir" ]]; then
        mkdir -p "$hooks_dir"
    fi
    
    # Create pre-commit hook
    cat > "$pre_commit_hook" << 'EOF'
#!/bin/bash
# Pre-commit hook to validate wireframes

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")"
VALIDATE_SCRIPT="$PROJECT_ROOT/scripts/validate-wireframes.sh"

if [[ -f "$VALIDATE_SCRIPT" ]]; then
    echo "Running wireframe validation..."
    if ! "$VALIDATE_SCRIPT" --verbose; then
        echo "❌ Wireframe validation failed!"
        echo "Fix wireframe violations or use --fix flag to auto-correct."
        echo "Run: $VALIDATE_SCRIPT --fix"
        exit 1
    fi
    echo "✅ Wireframe validation passed!"
else
    echo "⚠️  Wireframe validation script not found, skipping check"
fi
EOF
    
    chmod +x "$pre_commit_hook"
    log_message "SUCCESS" "Git pre-commit hook installed at: $pre_commit_hook"
}

# Main function
main() {
    local files=()
    
    # Initialize log file
    echo "=== Wireframe Validation Log - $(date) ===" >> "$LOG_FILE"
    
    # Check standards file
    check_standards_file
    
    # Determine files to process
    if [[ -n "$TARGET_FILE" ]]; then
        if [[ -f "$TARGET_FILE" ]]; then
            files=("$TARGET_FILE")
        elif [[ -d "$TARGET_FILE" ]]; then
            while IFS= read -r -d '' file; do
                files+=("$file")
            done < <(find_wireframe_files "$TARGET_FILE")
        else
            log_message "ERROR" "Target not found: $TARGET_FILE"
            return 2
        fi
    elif [[ "$CHECK_ALL" == true ]]; then
        while IFS= read -r -d '' file; do
            files+=("$file")
        done < <(find_wireframe_files "$PROJECT_ROOT")
    else
        # Default: check generated_doc directory and root wireframe files
        local search_dirs=("$PROJECT_ROOT/generated_doc" "$PROJECT_ROOT")
        for dir in "${search_dirs[@]}"; do
            if [[ -d "$dir" ]]; then
                while IFS= read -r file; do
                    if [[ -n "$file" ]]; then
                        files+=("$file")
                    fi
                done < <(find_wireframe_files "$dir")
            fi
        done
    fi
    
    if [[ ${#files[@]} -eq 0 ]]; then
        log_message "WARN" "No wireframe files found"
        echo "No wireframe files found to validate."
        return 0
    fi
    
    # Process files
    local violations
    if ! violations=$(process_files "${files[@]}"); then
        violations=$?
    fi
    
    # Summary
    echo ""
    echo "=== VALIDATION SUMMARY ==="
    echo "Files processed: ${#files[@]}"
    echo "Violations found: $violations"
    
    if [[ $violations -eq 0 ]]; then
        log_message "SUCCESS" "All wireframes comply with ASCII-only standards"
        echo -e "${GREEN}✅ All wireframes comply with ASCII-only standards!${NC}"
        return 0
    else
        log_message "ERROR" "Found $violations violations across wireframe files"
        echo -e "${RED}❌ Found $violations violations across wireframe files${NC}"
        
        if [[ "$AUTO_FIX" == false ]]; then
            echo ""
            echo "To automatically fix these issues, run:"
            echo "  $0 --fix"
            echo ""
            echo "To see detailed standards, check:"
            echo "  $WIREFRAME_STANDARDS_FILE"
        fi
        
        return 1
    fi
}

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -f|--fix)
            AUTO_FIX=true
            shift
            ;;
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -a|--all)
            CHECK_ALL=true
            shift
            ;;
        --setup-hooks)
            setup_git_hooks
            exit 0
            ;;
        -h|--help)
            usage
            exit 0
            ;;
        -*)
            echo "Unknown option: $1" >&2
            usage >&2
            exit 3
            ;;
        *)
            if [[ -z "$TARGET_FILE" ]]; then
                TARGET_FILE="$1"
            else
                echo "Too many arguments provided" >&2
                usage >&2
                exit 3
            fi
            shift
            ;;
    esac
done

# Run main function
main "$@"
