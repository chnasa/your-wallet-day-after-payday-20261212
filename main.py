"""Your Wallet the Day After Payday: One Honest Line.

Writes one line (<=200 characters) to /output/entry.txt, in the wallet's
own voice the day after payday, naming the exact bills and purchase that
emptied it.
"""

import os

LINE = (
    "Your wallet speaking: payday was yesterday, rent took $800, the vet "
    "took $112 for a swallowed hair tie, and you still bought the cat $19 "
    "salmon \u2014 I hold $0; he holds a dinner reservation."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
