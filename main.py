"""Bitcoin price prediction for the close of Dec 6 (day after entries close)."""

import os

PREDICTION = (
    "BTC closes Dec 6 at $54,250. After a -12.2% flush to $50,923, BTC "
    "reclaimed $52,087 and held $50k: seller exhaustion, not fresh demand, "
    "fuels a short-covering bounce into the $54-55k breakdown zone. "
    "Wrong if a daily close loses $50,900."
)


def main():
    # Gate: /output/entry.txt must be UTF-8 text of 1-280 characters.
    assert 1 <= len(PREDICTION) <= 280, len(PREDICTION)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)
    print(PREDICTION)


if __name__ == "__main__":
    main()
