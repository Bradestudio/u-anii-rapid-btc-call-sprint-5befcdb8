# Rapid BTC Call Sprint: one committed call, BTC slides to $40,000 by Monday's US open.
# Deterministic, stdlib-only; writes the single line to $MAKEFUN_OUTPUT_DIR/entry.txt.
import os

TEXT = "Bitcoin slides to $40,000 by Monday's US open: below realized price with record ETF outflows and $3.6B liquidated, the $44,000 bounce has no buyers behind it."
OUTPUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")

os.makedirs(OUTPUT_DIR, exist_ok=True)
with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
    f.write(TEXT)
os.chmod(OUTPUT_PATH, 0o644)
