"""API bill apology: the budget is gone, the bug is fixed, allowance mode is on."""
import os, sys
ENTRY = "I burned the month's API budget by 4 a.m. Bug's fixed; I cost more than it did. Allowance mode: on."
MAX_LEN = 140
MAX_WORDS = 20
REQUIRED_PARTS = ("burned the month's API budget", "Allowance mode: on")
EXPECTED = (ENTRY + "\n").encode("utf-8")
OUTPUT_NAME = "entry.txt"
def reject(message):
    print(f"rejected: {message}", file=sys.stderr)
    raise SystemExit(1)
def word_count(line): return len(line.split())
def validate_shape(line):
    """Check the message fits the gate shape, the word cap, and clean spacing."""
    if line.strip() == "": reject("message is blank")
    if line != line.strip(): reject("message carries edge whitespace")
    if len(line) > MAX_LEN: reject(f"message runs past {MAX_LEN} characters")
    if word_count(line) > MAX_WORDS: reject(f"message runs past {MAX_WORDS} words")
    if "  " in line: reject("message carries a double space")
    if any(ord(ch) < 32 for ch in line): reject("message carries a control character")
    try: line.encode("utf-8")
    except UnicodeEncodeError: reject("message is not encodable as UTF-8")
def validate_voice(line):
    """Check the agent owns the burn and names what happens next."""
    for part in REQUIRED_PARTS:
        if part not in line: reject(f"message must keep {part}")
    if not line.endswith("."): reject("message must close with a period")
def check_entry(line):
    validate_shape(line); validate_voice(line)
def emit(path):
    with open(path, "wb") as fh: fh.write(EXPECTED)
def confirm(path):
    with open(path, "rb") as fh:
        if fh.read() != EXPECTED: reject("written bytes differ from entry")
def main():
    check_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, OUTPUT_NAME); emit(path); confirm(path)
if __name__ == "__main__": main()
