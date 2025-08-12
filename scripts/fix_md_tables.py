#!/usr/bin/env python3
"""
MD Table Alignment Fixer
Finds and fixes markdown table alignment issues across all markdown files
"""

import os
import re
import glob
from typing import List, Tuple

def find_markdown_files(directory: str) -> List[str]:
    """Find all markdown files in the directory"""
    markdown_files = []
    for root, dirs, files in os.walk(directory):
        for file in files:
            if file.endswith('.md'):
                markdown_files.append(os.path.join(root, file))
    return markdown_files

def is_table_row(line: str) -> bool:
    """Check if a line is a markdown table row"""
    stripped = line.strip()
    return stripped.startswith('|') and stripped.endswith('|') and stripped.count('|') >= 2

def is_table_separator(line: str) -> bool:
    """Check if a line is a markdown table separator (---|---|---)"""
    stripped = line.strip()
    return bool(re.match(r'^\|(\s*:?-+:?\s*\|)+\s*$', stripped))

def parse_table_row(line: str) -> List[str]:
    """Parse a table row into cells"""
    stripped = line.strip()
    if not stripped.startswith('|') or not stripped.endswith('|'):
        return []
    
    # Remove leading and trailing |
    content = stripped[1:-1]
    
    # Split by | but handle escaped pipes
    cells = []
    current_cell = ""
    escaped = False
    
    for char in content:
        if char == '\\' and not escaped:
            escaped = True
            current_cell += char
        elif char == '|' and not escaped:
            cells.append(current_cell.strip())
            current_cell = ""
        else:
            escaped = False
            current_cell += char
    
    # Add the last cell
    cells.append(current_cell.strip())
    
    return cells

def find_table_blocks(lines: List[str]) -> List[Tuple[int, int]]:
    """Find start and end line numbers of table blocks"""
    table_blocks = []
    start_line = None
    
    for i, line in enumerate(lines):
        if is_table_row(line):
            if start_line is None:
                start_line = i
        else:
            if start_line is not None:
                table_blocks.append((start_line, i - 1))
                start_line = None
    
    # Handle table at end of file
    if start_line is not None:
        table_blocks.append((start_line, len(lines) - 1))
    
    return table_blocks

def calculate_column_widths(table_lines: List[str]) -> List[int]:
    """Calculate optimal column widths for alignment"""
    max_widths = []
    
    for line in table_lines:
        if is_table_row(line):
            cells = parse_table_row(line)
            # Ensure we have enough width slots
            while len(max_widths) < len(cells):
                max_widths.append(0)
            
            # Update max widths
            for j, cell in enumerate(cells):
                if j < len(max_widths):
                    max_widths[j] = max(max_widths[j], len(cell))
    
    return max_widths

def format_table_row(cells: List[str], widths: List[int], is_separator: bool = False) -> str:
    """Format a table row with proper alignment"""
    formatted_cells = []
    
    for i, cell in enumerate(cells):
        if i < len(widths):
            width = widths[i]
            if is_separator:
                # Handle separator rows (---|---|---)
                if cell.startswith(':') and cell.endswith(':'):
                    formatted_cells.append(f":{'-' * (width - 2)}:")
                elif cell.startswith(':'):
                    formatted_cells.append(f":{'-' * (width - 1)}")
                elif cell.endswith(':'):
                    formatted_cells.append(f"{'-' * (width - 1)}:")
                else:
                    formatted_cells.append('-' * width)
            else:
                # Regular content cells
                formatted_cells.append(cell.ljust(width))
        else:
            formatted_cells.append(cell)
    
    return f"| {' | '.join(formatted_cells)} |"

def fix_table_alignment(table_lines: List[str]) -> List[str]:
    """Fix alignment for a single table"""
    if not table_lines:
        return table_lines
    
    # Calculate column widths
    widths = calculate_column_widths(table_lines)
    
    if not widths:
        return table_lines
    
    fixed_lines = []
    
    for line in table_lines:
        if is_table_row(line):
            cells = parse_table_row(line)
            is_sep = is_table_separator(line)
            fixed_line = format_table_row(cells, widths, is_sep)
            fixed_lines.append(fixed_line)
        else:
            fixed_lines.append(line)
    
    return fixed_lines

def fix_markdown_tables(file_path: str) -> Tuple[bool, str]:
    """Fix markdown table alignment in a file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            lines = f.readlines()
        
        # Remove trailing newlines for processing
        lines = [line.rstrip('\n\r') for line in lines]
        
        # Find table blocks
        table_blocks = find_table_blocks(lines)
        
        if not table_blocks:
            return False, "No tables found"
        
        # Process tables from end to start to maintain line numbers
        tables_fixed = 0
        
        for start, end in reversed(table_blocks):
            table_lines = lines[start:end + 1]
            fixed_table = fix_table_alignment(table_lines)
            
            # Check if anything changed
            if table_lines != fixed_table:
                lines[start:end + 1] = fixed_table
                tables_fixed += 1
        
        if tables_fixed > 0:
            # Write back to file
            with open(file_path, 'w', encoding='utf-8') as f:
                for line in lines:
                    f.write(line + '\n')
            
            return True, f"Fixed {tables_fixed} tables"
        else:
            return False, "No alignment issues found"
    
    except Exception as e:
        return False, f"Error: {str(e)}"

def main():
    """Main function to process all markdown files"""
    workspace_root = "/Users/noppadon.s/Gitlab2/noppadon.s/multi-agent-copilot"
    
    # Find all markdown files
    markdown_files = find_markdown_files(workspace_root)
    
    print(f"Found {len(markdown_files)} markdown files")
    
    total_fixed = 0
    files_with_issues = 0
    
    for file_path in markdown_files:
        rel_path = os.path.relpath(file_path, workspace_root)
        fixed, message = fix_markdown_tables(file_path)
        
        if fixed:
            print(f"✅ {rel_path}: {message}")
            files_with_issues += 1
            if "Fixed" in message:
                total_fixed += int(message.split()[1])
        elif "No tables found" not in message:
            print(f"ℹ️  {rel_path}: {message}")
    
    print(f"\n📊 Summary:")
    print(f"   Files processed: {len(markdown_files)}")
    print(f"   Files with tables fixed: {files_with_issues}")
    print(f"   Total tables fixed: {total_fixed}")

if __name__ == "__main__":
    main()
