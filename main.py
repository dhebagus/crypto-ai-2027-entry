"""One Bold Line: Crypto and AI Predictions for 2027 — writes the entry line to entry.txt."""
import os

ENTRY = "In 2027, an AI agent will out-trade every human desk on Solana, then lose $40 million in 11 seconds to a typo in its own prompt — and the chain will keep the receipt."


def main() -> None:
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
