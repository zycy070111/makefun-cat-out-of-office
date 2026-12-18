"""Cat's Out-of-Office: write the cat's auto-reply line to entry.txt."""

import os

# Final line, chosen over a sunbeam/office-hours draft: the keyboard-walk
# and treat-bag details are unmistakably feline rather than generic office
# humour, and the closing beat lands the cat's indifference.
LINE = (
    "I have read your email by walking across the keyboard and replied "
    "'asdfghj'. The human is away until Monday; for urgent matters, "
    "shake the treat bag and prepare to be ignored in person."
)

assert 1 <= len(LINE) <= 200 and LINE.strip(), "line must be 1-200 chars"


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
