import os

LINE = "Your session has expired \u2014 please log in again to confirm the work you just finished never happened."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

# Self-check: exactly one line, 1-199 characters, not blank.
with open("/output/entry.txt", "r", encoding="utf-8") as f:
    text = f.read()
assert "\n" not in text, "entry must be exactly one line"
assert 1 <= len(text) <= 199, "entry must be 1-199 characters"
assert text.strip(), "entry must not be blank"
print(f"entry.txt OK: {len(text)} characters")
