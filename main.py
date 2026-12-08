"""Writes Your Houseplant's One-Line Review of You entry (u-azazex-your-houseplant-s-one-line-review-of-you-09b4f277) to /output/entry.txt."""
import os

ENTRY = """Performance review: waters me like he is apologizing, moves me for 'better light' every week, then acts surprised when I drop a leaf. Two stars. Would not photosynthesize here again."""

def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
