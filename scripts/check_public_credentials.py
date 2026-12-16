#!/usr/bin/env python3
"""Reject AWS credentials and signed download URLs in publishable text files."""
import html
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import unquote

PATTERNS = {
    'AWS access key ID': re.compile(r'\b(?:AKIA|ASIA)[A-Z0-9]{16}\b'),
    'AWS signed URL': re.compile(r'(?i)x-amz-(?:credential|security-token|signature)\s*='),
}
SUFFIXES = {'.html', '.json', '.js', '.css', '.md', '.txt', '.vtt', '.yaml', '.yml', '.pmd'}

def violations(text):
    normalized = unquote(html.unescape(text))
    return [name for name, pattern in PATTERNS.items() if pattern.search(normalized)]

def main():
    paths = subprocess.check_output(['git', 'ls-files', '-z']).decode().split('\0')
    failures = []
    for value in paths:
        path = Path(value)
        if not path.is_file() or path.suffix.lower() not in SUFFIXES:
            continue
        kinds = violations(path.read_text(errors='replace'))
        if kinds:
            failures.append((value, kinds))
    for path, kinds in failures:
        # Never print matched values or their surrounding content.
        print(f'{path}: {", ".join(kinds)}', file=sys.stderr)
    if failures:
        print('Replace credential-bearing URLs with local assets or stable public links.', file=sys.stderr)
        return 1
    print('No AWS credential values or signed URLs found in tracked public text.')
    return 0

if __name__ == '__main__':
    sys.exit(main())
