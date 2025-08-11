#!/usr/bin/env python3
"""
Wireframe Alignment Tools
Automated validation and fixing for ASCII wireframes
Based on WIREFRAME_ALIGNMENT_ALGORITHM.md
"""

import sys
from typing import List, Tuple, Optional, Dict
import argparse


class WireframeValidator:
    """Validates and fixes wireframe alignment issues"""
    
    def __init__(self):
        self.standard_widths = [60, 80, 100, 120, 132]
        self.border_chars = {'┌', '┐', '└', '┘', '├', '┤', '┬', '┴', '┼', '│', '─'}
        
    def detect_wireframes(self, content: str) -> List[Tuple[int, int, List[str]]]:
        """
        Detect wireframe blocks in markdown content
        Returns: List of (start_line, end_line, wireframe_lines)
        """
        lines = content.split('\n')
        wireframes = []
        current_wireframe = []
        start_line = None
        in_code_block = False
        code_block_has_wireframe = False
        
        for i, line in enumerate(lines):
            # Track code blocks
            if line.strip().startswith('```'):
                if in_code_block and code_block_has_wireframe and current_wireframe:
                    # End of code block with wireframes - validate it's a real wireframe
                    if self._is_valid_wireframe_block(current_wireframe):
                        wireframes.append((start_line, i-1, current_wireframe))
                    current_wireframe = []
                    start_line = None
                    code_block_has_wireframe = False
                
                in_code_block = not in_code_block
                continue
            
            # Check if line contains wireframe characters
            if any(char in line for char in self.border_chars):
                if start_line is None:
                    start_line = i
                current_wireframe.append(line)
                
                if in_code_block:
                    code_block_has_wireframe = True
            else:
                # End of wireframe block (if not in code block)
                if not in_code_block and current_wireframe and start_line is not None:
                    # Validate it's a real wireframe before adding
                    if self._is_valid_wireframe_block(current_wireframe):
                        wireframes.append((start_line, i-1, current_wireframe))
                    current_wireframe = []
                    start_line = None
        
        # Handle wireframe at end of file
        if current_wireframe and start_line is not None:
            if self._is_valid_wireframe_block(current_wireframe):
                wireframes.append((start_line, len(lines)-1, current_wireframe))
            
        return wireframes
    
    def _is_valid_wireframe_block(self, lines: List[str]) -> bool:
        """
        Determine if a group of lines with border characters is actually a wireframe
        """
        if len(lines) < 3:  # Real wireframes need at least top, content, bottom
            return False
        
        # Check if it looks like a proper wireframe structure
        has_top_border = any(line.strip().startswith('┌') for line in lines)
        has_bottom_border = any(line.strip().startswith('└') for line in lines)
        has_side_borders = any('│' in line and not line.strip().startswith('#') for line in lines)
        
        # Must have proper border structure
        if not (has_top_border and has_bottom_border and has_side_borders):
            return False
        
        # Exclude lines that are clearly just text mentioning border characters
        text_patterns = [
            'border chars',
            'characters align',
            'Create fixed borders',
            'Pad content',
            'border character'
        ]
        
        for line in lines:
            line_lower = line.lower()
            if any(pattern in line_lower for pattern in text_patterns):
                return False
        
        return True
    
    def analyze_wireframe(self, wireframe_lines: List[str]) -> Dict:
        """Analyze wireframe for alignment issues"""
        analysis = {
            'is_valid': True,
            'issues': [],
            'line_widths': [],
            'border_positions': [],
            'target_width': None,
            'needs_fixing': False
        }
        
        # Analyze each line
        for line in wireframe_lines:
            width = len(line)
            analysis['line_widths'].append(width)
            
            # Find rightmost border character position
            border_pos = None
            for j in range(len(line)-1, -1, -1):
                if line[j] in self.border_chars:
                    border_pos = j
                    break
            analysis['border_positions'].append(border_pos)
        
        # Determine target width
        if analysis['line_widths']:
            max_width = max(analysis['line_widths'])
            # Find closest standard width
            for width in self.standard_widths:
                if max_width <= width:
                    analysis['target_width'] = width
                    break
            else:
                analysis['target_width'] = max_width
        
        # Check for issues
        unique_widths = set(analysis['line_widths'])
        if len(unique_widths) > 1:
            analysis['is_valid'] = False
            analysis['needs_fixing'] = True
            analysis['issues'].append(f"Inconsistent line widths: {sorted(unique_widths)}")
        
        unique_border_positions = set(pos for pos in analysis['border_positions'] if pos is not None)
        if len(unique_border_positions) > 1:
            analysis['is_valid'] = False
            analysis['needs_fixing'] = True
            analysis['issues'].append(f"Misaligned borders at positions: {sorted(unique_border_positions)}")
        
        # Check for missing brackets
        content_text = '\n'.join(wireframe_lines)
        open_brackets = content_text.count('[')
        close_brackets = content_text.count(']')
        if open_brackets != close_brackets:
            analysis['is_valid'] = False
            analysis['needs_fixing'] = True
            analysis['issues'].append(f"Bracket mismatch: {open_brackets} '[' vs {close_brackets} ']'")
        
        return analysis
    
    def create_aligned_wireframe(self, content_lines: List[str], target_width: Optional[int] = None) -> List[str]:
        """
        Create properly aligned wireframe following the algorithm
        """
        if not content_lines:
            return []
        
        # Calculate target width if not provided
        if target_width is None:
            max_content = max(len(line.strip()) for line in content_lines) if content_lines else 0
            target_width = max_content + 4  # 2 for borders + 2 for padding
            
            # Round up to standard width
            for width in self.standard_widths:
                if target_width <= width:
                    target_width = width
                    break
            else:
                target_width = max(self.standard_widths)
        
        # Create wireframe
        result = []
        
        # Top border
        top_border = '┌' + '─' * (target_width - 2) + '┐'
        result.append(top_border)
        
        # Content lines
        for content in content_lines:
            content = content.strip()
            content_length = len(content)
            available_space = target_width - 4  # Account for '│ ' and ' │'
            
            if content_length > available_space:
                content = content[:available_space]
                content_length = available_space
            
            padding_needed = available_space - content_length
            padded_content = '│ ' + content + ' ' * padding_needed + ' │'
            
            assert len(padded_content) == target_width, "Content line width mismatch"
            result.append(padded_content)
        
        # Bottom border
        bottom_border = '└' + '─' * (target_width - 2) + '┘'
        result.append(bottom_border)
        
        return result
    
    def fix_wireframe_alignment(self, wireframe_lines: List[str]) -> List[str]:
        """Fix alignment issues in existing wireframe"""
        if not wireframe_lines:
            return wireframe_lines
        
        analysis = self.analyze_wireframe(wireframe_lines)
        if not analysis['needs_fixing']:
            return wireframe_lines
        
        target_width = analysis['target_width']
        fixed_lines = []
        
        for line in wireframe_lines:
            # Skip empty lines
            if not line.strip():
                fixed_lines.append('')
                continue
            
            # Determine line type and fix accordingly
            line_clean = line.strip()
            
            if line_clean.startswith('┌') and line_clean.endswith('┐'):
                # Top border
                fixed_line = '┌' + '─' * (target_width - 2) + '┐'
            elif line_clean.startswith('└') and line_clean.endswith('┘'):
                # Bottom border
                fixed_line = '└' + '─' * (target_width - 2) + '┘'
            elif line_clean.startswith('├') and line_clean.endswith('┤'):
                # Middle border
                fixed_line = '├' + '─' * (target_width - 2) + '┤'
            elif line_clean.startswith('│') and line_clean.endswith('│'):
                # Content line
                content = line[2:-2] if len(line) >= 4 else line[1:-1] if len(line) >= 2 else line
                content = content.rstrip()
                
                available_space = target_width - 4
                if len(content) > available_space:
                    content = content[:available_space]
                
                padding_needed = available_space - len(content)
                fixed_line = '│ ' + content + ' ' * padding_needed + ' │'
            else:
                # Unknown format, pad to target width
                if len(line_clean) < target_width:
                    padding = target_width - len(line_clean)
                    fixed_line = line_clean + ' ' * padding
                else:
                    fixed_line = line_clean[:target_width]
            
            fixed_lines.append(fixed_line)
        
        return fixed_lines
    
    def validate_file(self, filepath: str) -> Dict:
        """Validate all wireframes in a file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except (IOError, OSError, UnicodeDecodeError) as e:
            return {'error': f"Cannot read file: {e}"}
        
        wireframes = self.detect_wireframes(content)
        results = {
            'file': filepath,
            'wireframes_count': len(wireframes),
            'wireframes': [],
            'all_valid': True,
            'needs_fixing': False
        }
        
        for i, (start_line, end_line, wireframe_lines) in enumerate(wireframes):
            analysis = self.analyze_wireframe(wireframe_lines)
            wireframe_result = {
                'index': i,
                'start_line': start_line + 1,  # 1-based line numbers
                'end_line': end_line + 1,
                'lines_count': len(wireframe_lines),
                'analysis': analysis
            }
            results['wireframes'].append(wireframe_result)
            
            if not analysis['is_valid']:
                results['all_valid'] = False
            if analysis['needs_fixing']:
                results['needs_fixing'] = True
        
        return results
    
    def fix_file(self, filepath: str, backup: bool = True) -> Dict:
        """Fix all wireframes in a file"""
        try:
            with open(filepath, 'r', encoding='utf-8') as f:
                content = f.read()
        except (IOError, OSError, UnicodeDecodeError) as e:
            return {'error': f"Cannot read file: {e}"}
        
        # Create backup if requested
        if backup:
            backup_path = filepath + '.backup'
            try:
                with open(backup_path, 'w', encoding='utf-8') as f:
                    f.write(content)
            except (IOError, OSError) as e:
                return {'error': f"Cannot create backup: {e}"}
        
        lines = content.split('\n')
        wireframes = self.detect_wireframes(content)
        
        # Process wireframes in reverse order to maintain line numbers
        fixes_applied = 0
        for start_line, end_line, wireframe_lines in reversed(wireframes):
            analysis = self.analyze_wireframe(wireframe_lines)
            if analysis['needs_fixing']:
                fixed_wireframe = self.fix_wireframe_alignment(wireframe_lines)
                # Replace the wireframe in the content
                lines[start_line:end_line+1] = fixed_wireframe
                fixes_applied += 1
        
        # Write fixed content back to file
        try:
            with open(filepath, 'w', encoding='utf-8') as f:
                f.write('\n'.join(lines))
        except (IOError, OSError) as e:
            return {'error': f"Cannot write file: {e}"}
        
        return {
            'success': True,
            'fixes_applied': fixes_applied,
            'backup_created': backup_path if backup else None
        }


def main():
    """Command line interface for wireframe tools"""
    parser = argparse.ArgumentParser(
        description='Wireframe Alignment Tools - Validate and fix ASCII wireframe alignment',
        epilog="""
Examples:
  %(prog)s validate wireframes.md              # Check single file
  %(prog)s fix wireframes.md                   # Fix single file  
  %(prog)s check-all                           # Scan all files
  %(prog)s validate *.md                       # Check multiple files
        """,
        formatter_class=argparse.RawDescriptionHelpFormatter
    )
    parser.add_argument('command', choices=['validate', 'fix', 'check-all'], 
                       help='Command to execute')
    parser.add_argument('files', nargs='*', help='Files to process')
    parser.add_argument('--no-backup', action='store_true', 
                       help='Skip creating backup when fixing')
    parser.add_argument('--verbose', '-v', action='store_true', 
                       help='Verbose output')
    
    args = parser.parse_args()
    validator = WireframeValidator()
    
    if args.command == 'validate':
        if not args.files:
            print("Error: No files specified for validation")
            sys.exit(1)
        
        all_valid = True
        for filepath in args.files:
            result = validator.validate_file(filepath)
            if 'error' in result:
                print(f"❌ {filepath}: {result['error']}")
                all_valid = False
                continue
            
            if result['all_valid']:
                print(f"✅ {filepath}: All {result['wireframes_count']} wireframes valid")
            else:
                print(f"❌ {filepath}: {result['wireframes_count']} wireframes found, issues detected")
                if args.verbose:
                    for wf in result['wireframes']:
                        if not wf['analysis']['is_valid']:
                            print(f"   Wireframe {wf['index']+1} (lines {wf['start_line']}-{wf['end_line']}): {', '.join(wf['analysis']['issues'])}")
                all_valid = False
        
        sys.exit(0 if all_valid else 1)
    
    elif args.command == 'fix':
        if not args.files:
            print("Error: No files specified for fixing")
            sys.exit(1)
        
        for filepath in args.files:
            result = validator.fix_file(filepath, backup=not args.no_backup)
            if 'error' in result:
                print(f"❌ {filepath}: {result['error']}")
            else:
                print(f"✅ {filepath}: {result['fixes_applied']} wireframes fixed")
                if result.get('backup_created'):
                    print(f"   Backup created: {result['backup_created']}")
    
    elif args.command == 'check-all':
        # Find all markdown files with wireframes
        import glob
        md_files = []
        for pattern in ['**/*.md', '**/**/*.md']:
            md_files.extend(glob.glob(pattern, recursive=True))
        
        wireframe_files = []
        for filepath in md_files:
            try:
                result = validator.validate_file(filepath)
                if result.get('wireframes_count', 0) > 0:
                    wireframe_files.append((filepath, result))
            except (IOError, OSError, UnicodeDecodeError):
                continue
        
        print(f"Found {len(wireframe_files)} files with wireframes:")
        all_valid = True
        for filepath, result in wireframe_files:
            if result['all_valid']:
                print(f"✅ {filepath}: {result['wireframes_count']} wireframes")
            else:
                print(f"❌ {filepath}: {result['wireframes_count']} wireframes (issues found)")
                all_valid = False
        
        if not all_valid:
            print("\nRun with 'fix' command to automatically fix issues")
        
        sys.exit(0 if all_valid else 1)


if __name__ == '__main__':
    main()
