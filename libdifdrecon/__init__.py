"""
libdifdrecon - A library for creating diffs that ignore whitespace-only changes.

This library provides utilities to compare text files and generate unified diffs
while filtering out changes that are purely whitespace-related.
"""

from .core import (
    diff_ignore_whitespace,
    diff_files_ignore_whitespace,
    diff_lines_ignore_whitespace,
)

__version__ = "0.1.0"
__author__ = "Chat Udom"
__email__ = "chatudom@gmail.com"

__all__ = [
    "diff_ignore_whitespace",
    "diff_files_ignore_whitespace", 
    "diff_lines_ignore_whitespace",
]
