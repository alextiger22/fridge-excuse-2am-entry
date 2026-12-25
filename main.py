import os

# Fridge Excuse entry: write the line to /output/entry.txt and print it.
LINE = "The snacks filed for divorce. They cited 'being stared at nightly.' I granted it."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
