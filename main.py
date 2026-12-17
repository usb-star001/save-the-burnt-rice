import os

ENTRY = (
    "1. Heat off: pot on a wet towel, lid cracked 1 min, so burning stops and steam vents. "
    "2. Flat-spoon top rice into a bowl, 1 cm above the crust; never scrape. "
    "3. Cover with a dry towel and lid 3 min, then fluff: steam carries smoke into the towel, grains stay separate; saves 3/4."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
