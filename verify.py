"""Rebuild the Merkle root shown in the header and check it against README.md.

    pip install blake3
    python verify.py
"""
import re
from pathlib import Path
from blake3 import blake3

CLAIMS = [
    "agents: prove what happened",
    "software: expose what it costs",
    "construction: record what was actually done",
    "identity: preserve what was actually there",
]


def h(data: bytes) -> bytes:
    return blake3(data).digest()


leaves = [h(c.encode("utf-8")) for c in CLAIMS]
left, right = h(leaves[0] + leaves[1]), h(leaves[2] + leaves[3])
root = h(left + right).hex()

for claim, leaf in zip(CLAIMS, leaves):
    print(f"{leaf.hex()[:16]}  {claim}")
print(f"root  {root}")

stated = re.search(r"root\s+`([0-9a-f]{64})`", Path(__file__).with_name("README.md").read_text(encoding="utf-8"))
if not stated:
    raise SystemExit("FAIL  no root found in README.md")
if stated.group(1) != root:
    raise SystemExit(f"FAIL  README states {stated.group(1)}")
print("OK    README root matches")
