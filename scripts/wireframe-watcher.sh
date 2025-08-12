#!/bin/bash

# Automated Wireframe Checker for Markdown Files
# Runs validation whenever markdown files are created or updated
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
VALIDATOR_SCRIPT="$SCRIPT_DIR/validate-wireframes.sh"
WATCH_LOG="$PROJECT_ROOT/wireframe_watch.log"

# Configuration
WATCH_DIRS=("$PROJECT_ROOT/generated_doc" "$PROJECT_ROOT")
AUTO_FIX_ENABLED=false
VERBOSE=false
DAEMON_MODE=false
POLL_INTERVAL=5

# Function to print usage information
usage() {
    cat << EOF
Usage: $0 [OPTIONS]

Monitors markdown files for changes and automatically validates wireframes.

OPTIONS:
    -f, --auto-fix      Enable automatic fixing of wireframe violations
    -v, --verbose       Enable verbose output
    -d, --daemon        Run in daemon mode (continuous monitoring)
    -i, --interval SEC  Polling interval in seconds (default: 5)
    -h, --help          Show this help message

EXAMPLES:
    $0                  # One-time check of all markdown files
    $0 -f               # One-time check with auto-fix
    $0 -d               # Run as daemon monitoring file changes
    $0 -d -f -v         # Daemon mode with auto-fix and verbose output

EXIT CODES:
    0    Success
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
    
    echo "[$timestamp] [$level] $message" >> "$WATCH_LOG"
    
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

# Function to check if fswatch is available
check_fswatch() {
    if command -v fswatch >/dev/null 2>&1; then
        return 0
    else
        return 1
    fi
}

# Function to install fswatch on macOS
install_fswatch() {
    log_message "INFO" "fswatch not found, attempting to install..."
    
    if command -v brew >/dev/null 2>&1; then
        echo "Installing fswatch using Homebrew..."
        brew install fswatch
        return $?
    else
        echo "Homebrew not found. Please install fswatch manually:"
        echo "  brew install fswatch"
        echo "Or visit: https://github.com/emcrisostomo/fswatch"
        return 1
    fi
}

# Function to validate a specific file
validate_file() {
    local file="$1"
    
    log_message "INFO" "Validating changed file: $file"
    
    # Check if file contains wireframes
    if ! grep -q '┌\|┐\|└\|┘\|├\|┤\|┬\|┴\|┼\|─\|│\|\[.*\].*\[.*\]' "$file" 2>/dev/null; then
        log_message "INFO" "File does not contain wireframes, skipping: $file"
        return 0
    fi
    
    # Run validation
    local validator_args=()
    if [[ "$AUTO_FIX_ENABLED" == true ]]; then
        validator_args+=("--fix")
    fi
    if [[ "$VERBOSE" == true ]]; then
        validator_args+=("--verbose")
    fi
    
    if "$VALIDATOR_SCRIPT" "${validator_args[@]}" "$file"; then
        log_message "SUCCESS" "Wireframe validation passed for: $file"
        return 0
    else
        log_message "ERROR" "Wireframe validation failed for: $file"
        return 1
    fi
}

# Function to validate all markdown files
validate_all_files() {
    log_message "INFO" "Running full wireframe validation"
    
    local validator_args=()
    if [[ "$AUTO_FIX_ENABLED" == true ]]; then
        validator_args+=("--fix")
    fi
    if [[ "$VERBOSE" == true ]]; then
        validator_args+=("--verbose")
    fi
    
    if "$VALIDATOR_SCRIPT" "${validator_args[@]}"; then
        log_message "SUCCESS" "Full wireframe validation completed successfully"
        return 0
    else
        log_message "ERROR" "Full wireframe validation found violations"
        return 1
    fi
}

# Function to monitor files using fswatch
monitor_with_fswatch() {
    log_message "INFO" "Starting file monitoring with fswatch"
    
    # Build watch directories that exist
    local existing_dirs=()
    for dir in "${WATCH_DIRS[@]}"; do
        if [[ -d "$dir" ]]; then
            existing_dirs+=("$dir")
        fi
    done
    
    if [[ ${#existing_dirs[@]} -eq 0 ]]; then
        log_message "ERROR" "No valid directories to monitor"
        return 1
    fi
    
    log_message "INFO" "Monitoring directories: ${existing_dirs[*]}"
    
    # Use fswatch to monitor for changes
    fswatch -r -e ".*" -i "\\.md$" "${existing_dirs[@]}" | while read -r file; do
        if [[ -f "$file" && "$file" == *.md ]]; then
            log_message "INFO" "Detected change in: $file"
            validate_file "$file"
        fi
    done
}

# Function to monitor files using polling (fallback)
monitor_with_polling() {
    log_message "INFO" "Starting file monitoring with polling (interval: ${POLL_INTERVAL}s)"
    
    # Create file to track timestamps
    local timestamp_file=$(mktemp)
    trap "rm -f $timestamp_file" EXIT
    
    # Initial scan
    find "${WATCH_DIRS[@]}" -name "*.md" -type f -exec stat -f "%m %N" {} \; 2>/dev/null | sort > "$timestamp_file"
    
    while true; do
        sleep "$POLL_INTERVAL"
        
        # Get current timestamps
        local current_timestamps=$(mktemp)
        find "${WATCH_DIRS[@]}" -name "*.md" -type f -exec stat -f "%m %N" {} \; 2>/dev/null | sort > "$current_timestamps"
        
        # Compare with previous timestamps
        local changed_files
        changed_files=$(comm -13 "$timestamp_file" "$current_timestamps" | cut -d' ' -f2-)
        
        if [[ -n "$changed_files" ]]; then
            while IFS= read -r file; do
                if [[ -n "$file" ]]; then
                    log_message "INFO" "Detected change in: $file"
                    validate_file "$file"
                fi
            done <<< "$changed_files"
        fi
        
        # Update timestamp file
        cp "$current_timestamps" "$timestamp_file"
        rm -f "$current_timestamps"
    done
}

# Function to setup file monitoring
setup_monitoring() {
    if check_fswatch; then
        monitor_with_fswatch
    else
        echo -e "${YELLOW}fswatch not available, falling back to polling method${NC}"
        echo "For better performance, install fswatch:"
        echo "  brew install fswatch"
        echo ""
        monitor_with_polling
    fi
}

# Function to run one-time validation
run_once() {
    echo "Running one-time wireframe validation..."
    validate_all_files
}

# Signal handlers for daemon mode
setup_signal_handlers() {
    trap 'log_message "INFO" "Received SIGTERM, shutting down..."; exit 0' TERM
    trap 'log_message "INFO" "Received SIGINT, shutting down..."; exit 0' INT
}

# Main function
main() {
    # Initialize log file
    echo "=== Wireframe Watch Log - $(date) ===" >> "$WATCH_LOG"
    
    # Check if validator script exists
    if [[ ! -f "$VALIDATOR_SCRIPT" ]]; then
        log_message "ERROR" "Validator script not found: $VALIDATOR_SCRIPT"
        return 2
    fi
    
    # Make sure validator script is executable
    chmod +x "$VALIDATOR_SCRIPT"
    
    if [[ "$DAEMON_MODE" == true ]]; then
        log_message "INFO" "Starting wireframe monitoring daemon"
        setup_signal_handlers
        
        # Check if already running
        local pidfile="$PROJECT_ROOT/wireframe_watch.pid"
        if [[ -f "$pidfile" ]] && kill -0 "$(cat "$pidfile")" 2>/dev/null; then
            log_message "ERROR" "Wireframe watcher is already running (PID: $(cat "$pidfile"))"
            return 1
        fi
        
        # Write PID file
        echo $$ > "$pidfile"
        trap "rm -f $pidfile" EXIT
        
        echo "Starting wireframe monitoring daemon..."
        echo "PID: $$"
        echo "Log file: $WATCH_LOG"
        echo "Press Ctrl+C to stop"
        
        setup_monitoring
    else
        run_once
    fi
}

# Parse command line arguments
while [[ $# -gt 0 ]]; do
    case $1 in
        -f|--auto-fix)
            AUTO_FIX_ENABLED=true
            shift
            ;;
        -v|--verbose)
            VERBOSE=true
            shift
            ;;
        -d|--daemon)
            DAEMON_MODE=true
            shift
            ;;
        -i|--interval)
            if [[ -n "$2" && "$2" =~ ^[0-9]+$ ]]; then
                POLL_INTERVAL="$2"
                shift 2
            else
                echo "Invalid interval value: $2" >&2
                usage >&2
                exit 3
            fi
            ;;
        --install-fswatch)
            install_fswatch
            exit $?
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
            echo "Unexpected argument: $1" >&2
            usage >&2
            exit 3
            ;;
    esac
done

# Run main function
main "$@"
