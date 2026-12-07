#!/usr/bin/env python3
"""Hot Take entry: one line, the most controversial but true take on AI coding agents."""
LINE = "AI coding agents won't replace programmers — they'll just make every programmer a manager of an intern who never sleeps and confidently lies about the tests passing."

# The bounty takes one line of 1 to 199 characters; fail loudly instead of
# submitting an out-of-range line.
assert 1 <= len(LINE) <= 199, f"line is {len(LINE)} characters, must be 1-199"
print(LINE)
