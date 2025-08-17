"""
Core functionality for libdifdrecon.

This module contains the main diff functionality that ignores whitespace-only changes.
"""

import difflib
from pathlib import Path
from typing import Dict, List, Union


def _normalize_space(lines: List[str]) -> List[str]:
    """Reduce consecutive spaces to a single space in each line."""
    return [' '.join(line.split()) for line in lines]


def _make_unified_diff(old_lines: List[str], new_lines: List[str]) -> List[str]:
    """Create a unified diff from two lists of lines."""
    return list(difflib.unified_diff(
        old_lines, new_lines, 
        lineterm=''
    ))


def diff_lines_ignore_whitespace(old_lines: List[str], new_lines: List[str]) -> List[str]:
    """
    Create a unified diff that ignores whitespace-only changes.
    
    Args:
        old_lines: List of lines from the old content
        new_lines: List of lines from the new content

    Returns:
        List of diff lines, filtered to exclude whitespace-only changes
    """
    # Normalize lines for whitespace comparison
    old_normalized = [line.strip() for line in _normalize_space(old_lines)]
    new_normalized = [line.strip() for line in _normalize_space(new_lines)]
    
    diff_normalized = _make_unified_diff(old_normalized, new_normalized)

    old_line_c = 0;
    new_line_c = 0;
    return_lines = []
    for line in diff_normalized:
        if line.startswith('@@'):
            # Extract line numbers from the header
            parts = line.split(" ")
            old_line_c = int(parts[1].split(',')[0][1:]) - 1  # 0-based index
            new_line_c = int(parts[2].split(',')[0][1:]) - 1
            return_lines.append(line)
            continue

        if old_line_c == 0 and new_line_c == 0:
            continue
        
        if line.startswith('-'):
            return_lines.append('-'+old_lines[old_line_c])
            old_line_c = old_line_c + 1
            continue

        if line.startswith('+'):
            return_lines.append('+'+new_lines[new_line_c])
            new_line_c = new_line_c + 1
            continue

        return_lines.append(' '+new_lines[new_line_c])
        old_line_c = old_line_c + 1
        new_line_c = new_line_c + 1

    return return_lines


def diff_ignore_whitespace(old_content: str, new_content: str) -> List[str]:
    """
    Create a unified diff that ignores whitespace-only changes.
    
    Args:
        old_content: String content of the old version
        new_content: String content of the new version
        
    Returns:
        List of diff lines, filtered to exclude whitespace-only changes
    """
    old_lines = old_content.splitlines(keepends=True)
    new_lines = new_content.splitlines(keepends=True)
    
    return diff_lines_ignore_whitespace(old_lines, new_lines)


def diff_files_ignore_whitespace(old_file: Union[str, Path], new_file: Union[str, Path]) -> List[str]:
    """
    Create a unified diff between two files that ignores whitespace-only changes.
    
    Args:
        old_file: Path to the old file
        new_file: Path to the new file
        
    Returns:
        List of diff lines, filtered to exclude whitespace-only changes
        
    Raises:
        FileNotFoundError: If either file doesn't exist
        IOError: If there's an error reading the files
    """
    old_path = Path(old_file)
    new_path = Path(new_file)
    
    if not old_path.exists():
        raise FileNotFoundError(f"Old file not found: {old_path}")
    if not new_path.exists():
        raise FileNotFoundError(f"New file not found: {new_path}")
    
    try:
        old_content = old_path.read_text(encoding='utf-8')
        new_content = new_path.read_text(encoding='utf-8')
    except Exception as e:
        raise IOError(f"Error reading files: {e}")
    
    return diff_ignore_whitespace(old_content, new_content)
