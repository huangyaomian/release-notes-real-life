import os

TEXT = "v1.9.3 — Patched the snooze button: it now delays the alarm by exactly 9 minutes instead of your entire morning. WONTFIX: you still hit it four times."
assert 1 <= len(TEXT) <= 160, len(TEXT)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(TEXT)
