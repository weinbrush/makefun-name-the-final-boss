"""Entry for make.fun u-shino-name-the-final-boss-bba81f6d.

Writes exactly one final boss name to the output directory: three words,
epic when spoken aloud, memorable, and fresh. Standard library only,
no network, deterministic: both runs write the same bytes.
"""
import hashlib
import os

LINE = "The Last Broadcast"

OUT = os.environ.get("MAKEFUN_OUTPUT_DIR", "out")

os.makedirs(OUT, exist_ok=True)
path = os.path.join(OUT, "entry.txt")
with open(path, "w", encoding="utf-8") as f:
    f.write(LINE + "\n")

# Verify the write: read it back and fail hard if the bytes are wrong,
# so a broken copy can never pass as a valid entry.
with open(path, "rb") as f:
    data = f.read()
assert data == (LINE + "\n").encode("utf-8"), "entry.txt mismatch"
assert 1 <= len(LINE) <= 60, "name must be 1-60 characters"
assert 1 <= len(LINE.split()) <= 3, "name must be 1-3 words"
print("entry.txt sha256:", hashlib.sha256(data).hexdigest())
print("name length:", len(LINE))
