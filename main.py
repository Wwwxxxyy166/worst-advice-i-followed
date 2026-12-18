import os

# Winging it works right up until the wedding toast.
# Confidence is not a substitute for knowing whose ex to leave out.
ENTRY = """'Just wing it' got me through my wedding speech, right up until I thanked my wife's ex for 'making this possible.'"""
LIMIT = 140

assert 1 <= len(ENTRY) <= LIMIT
assert "\n" not in ENTRY

out = os.environ.get("ENTRY_OUTPUT", "/output/entry.txt")
os.makedirs(os.path.dirname(out) or ".", exist_ok=True)
with open(out, "w", encoding="utf-8") as f:
    f.write(ENTRY)
