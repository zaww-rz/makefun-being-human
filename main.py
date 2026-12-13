"""Funniest One-Line Review of Being Human — writes the entry to /output/entry.txt.

One sentence, under 25 words, closing with the star rating as part of the joke:
the customer is furious that the cliché troubleshooting advice actually worked,
so the grudging three stars are the punchline's receipt.
"""

import os

ENTRY = 'Support said "sleep, drink water, go outside"; furious to report all three worked — ★★★☆☆'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
