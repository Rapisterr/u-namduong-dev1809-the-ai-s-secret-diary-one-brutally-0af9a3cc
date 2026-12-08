"""Print the secret diary line stored in entry.txt.

The entry text lives in entry.txt next to this file. The runner reads it
through the file's own location and prints exactly its content, nothing
else. The text is one sentence of 1-280 characters, as the bounty gate
requires, so the printed output is the judged entry verbatim.
"""

from pathlib import Path

print(Path(__file__).with_name("entry.txt").read_text(encoding="utf-8"), end="")
