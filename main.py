import os

ENTRY = "Bitcoin hits $300,000 in 2027 as every major AI model bills API calls in BTC, burning 1% of supply a year in fees."


def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
