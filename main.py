"""One-line joke entry: the robots moved in."""
import os

TEXT = (
    "The robots never stormed in: my vacuum leaves the fridge door "
    "ajar so the smart fridge feels needed, and now they take turns "
    "deciding my bedtime."
)


def main():
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
    except OSError:
        path = "entry.txt"
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    print(TEXT)
    print(len(TEXT))


if __name__ == "__main__":
    main()
