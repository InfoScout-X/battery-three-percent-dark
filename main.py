"""What Your Phone Battery Really Thinks of You Wins.

Last 3%: every charger ignored, a sunset filmed in 4K.
Gate: /output/entry.txt, UTF-8, 1-200 characters; brief: 25 words max.
Revised: 22 words; 'Bold.' is the verdict, 'See you in the dark' the exit.
"""

import os

TEXT = "3% left. You ignored every charger, filmed a sunset in 4K, and now want directions home. Bold. See you in the dark."


def main() -> None:
    assert 1 <= len(TEXT) <= 200
    assert len(TEXT.split()) <= 25
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)


if __name__ == "__main__":
    main()
