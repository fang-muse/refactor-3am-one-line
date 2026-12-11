from pathlib import Path

LINE = "At 3am I refactored the auth system nobody asked me to touch; it now logs everyone in as admin, but only on Tuesdays, which I consider a feature."

OUTPUT = Path("/output/entry.txt")

def validate(line: str) -> None:
    """Enforce the bounty contract: exactly one line, 1-160 UTF-8 chars, not only whitespace."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    if not 1 <= len(line.encode("utf-8")) <= 160:
        raise ValueError("entry must be 1-160 UTF-8 characters")

def main() -> None:
    validate(LINE)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
