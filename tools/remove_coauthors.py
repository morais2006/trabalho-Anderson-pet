#!/usr/bin/env python3
import sys, re
msg = sys.stdin.read()
# Remove any Co-authored-by variants even if concatenated without newline (case-insensitive)
msg = re.sub(r'(?im)\s*co-?authored-by:.*', '', msg)
# Trim trailing whitespace on lines
msg = '\n'.join(line.rstrip() for line in msg.splitlines()) + '\n'
sys.stdout.write(msg)
