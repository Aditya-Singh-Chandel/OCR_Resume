
import re

def extract_tables(markdown_text):
    tables = []
    lines = markdown_text.split('\n')
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        # Detect table start or separator
        if line.startswith('|') and '|---' in line:
            # We found a separator, so we are in a table.
            # Backtrack to find the start (header)
            start = i
            while start > 0 and lines[start-1].strip().startswith('|'):
                start -= 1
            
            # Walk forward to find the end
            end = i
            while end < len(lines) - 1 and lines[end+1].strip().startswith('|'):
                end += 1
            
            # Extract the block
            table_block = '\n'.join(lines[start:end+1])
            tables.append(table_block)
            
            # Move index
            i = end + 1
        else:
            i += 1
    return tables

test_md = """
Some text
| H1 | H2 |
|---|---|
| D1 | D2 |
| D3 | D4 |

More text
| A | B |
|---|---|
| 1 | 2 |
End
"""

print(extract_tables(test_md))
