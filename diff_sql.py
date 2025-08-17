#!/usr/bin/env python3
"""
Simple SQL file diff using Python's difflib that tries to ignore whitespace diffs.
"""

import sys
import difflib
from pathlib import Path
from typing import Dict, List


OLD = Path("samples/oldcontent.sql")
NEW = Path("samples/newcontent_just_space.sql")


def read_file_lines(path: Path):
    if not path.exists():
        print(f"Error: file not found: {path}", file=sys.stderr)
        sys.exit(2)
    try:
        # Read with universal newlines and keep line endings for proper diff output
        return path.read_text(encoding="utf-8").splitlines(keepends=True)
    except Exception as e:
        print(f"Error reading {path}: {e}", file=sys.stderr)
        sys.exit(3)


def reconstruct_diff(old_lines, new_lines) -> Dict[str, List[str]]:
    """Reconstruct the diff from old and new lines."""

    def create_diff_block(diff):
        """Create a diff block from the given lines."""
        blocks = {}
        block_lines = []
        block_header = None

        for line in diff:
            if line.startswith('@@'):
                if len(block_lines) > 0:
                    if block_header:
                        blocks[block_header] = block_lines
                    
                block_lines = [line]
                block_header = line
            else:
                block_lines.append(line)

        # handle the last block
        if len(block_lines) > 0:
            if block_header:
                blocks[block_header] = block_lines

        return blocks

    def normalize_line(line):
        line = line.lstrip('\t ')  
        return line.rstrip('\t ')  

    def normalize_space(lines):
        """reduce consecutive spaces to a single space"""
        return [' '.join(line.split()) for line in lines]

    def make_unified_diff(old_lines, new_lines) -> List[str]:
        diff = list(difflib.unified_diff(old_lines, new_lines, lineterm=''))

        return diff

    old_lines_strip = [normalize_line(line) for line in normalize_space(old_lines)]
    new_lines_strip = [normalize_line(line) for line in normalize_space(new_lines)]

    diff_orig = make_unified_diff(old_lines, new_lines)
    diff_no_space = make_unified_diff(old_lines_strip, new_lines_strip)

    blocks_orig = create_diff_block(diff_orig)
    blocks_no_space = create_diff_block(diff_no_space)

    blocks = {}
    for header, lines in blocks_no_space.items():
        if header in blocks_orig:
            blocks[header] = blocks_orig[header]

    return blocks

def main():
    old_lines = read_file_lines(OLD)
    new_lines = read_file_lines(NEW)

    diff_orig = list(difflib.unified_diff(old_lines, new_lines, lineterm=''))

    print("\n\n🚨 diff w/o ignoring white spaces")
    print("=" * 60)
    for line in diff_orig:
        print(line.rstrip('\n'))
    
    print("\n\n🚨 diff, ignoring white space")
    print("=" * 60)
    blocks = reconstruct_diff(old_lines, new_lines)
    for header, lines in blocks.items():
        for line in lines:
            print(line.rstrip('\n'))



if __name__ == "__main__":
    main()


# 🚨 diff w/o stripping
# ============================================================
# --- 
# +++ 
# @@ -4,8 +4,8 @@
#  SELECT @Keyword = 'OrgTraitReportBasePath'
#  IF NOT EXISTS(Select Sys_Cfg_Key from System_Configuration Where Sys_Cfg_Keyword = @Keyword and Sys_Cfg_Module_Code = @Module)
#  BEGIN
# -    INSERT INTO System_Configuration(Sys_Cfg_Keyword, Sys_Cfg_Module_Code, Sys_Cfg_Value, Sys_Cfg_Comp_Key) 
# -        VALUES (@Keyword,@Module,null,null)
# +        INSERT INTO System_Configuration(Sys_Cfg_Keyword, Sys_Cfg_Module_Code, Sys_Cfg_Value, Sys_Cfg_Comp_Key) 
# +            VALUES (@Keyword,@Module,null,null)
#  END
 
#  SELECT @Keyword = 'FaxStatusPollingIntervalSeconds'
# @@ -19,7 +19,8 @@
#  SELECT @Keyword = 'UseSQLCECaching'
#  IF EXISTS(Select Sys_Cfg_Key from System_Configuration Where Sys_Cfg_Keyword = @Keyword and Sys_Cfg_Module_Code = @Module)
#  BEGIN
# +    -- this is a change by remove 'and'
#      DELETE FROM System_Configuration
# -    WHERE Sys_Cfg_Keyword = @Keyword and Sys_Cfg_Module_Code = @Module
# +    WHERE Sys_Cfg_Keyword = @Keyword 
#  END
 


# 🚨 diff w/ stripping
# ============================================================
# --- 
# +++ 
# @@ -19,7 +19,8 @@
#  SELECT @Keyword = 'UseSQLCECaching'
#  IF EXISTS(Select Sys_Cfg_Key from System_Configuration Where Sys_Cfg_Keyword = @Keyword and Sys_Cfg_Module_Code = @Module)
#  BEGIN
# +-- this is a change by remove 'and'
#  DELETE FROM System_Configuration
# -WHERE Sys_Cfg_Keyword = @Keyword and Sys_Cfg_Module_Code = @Module
# +WHERE Sys_Cfg_Keyword = @Keyword
#  END
