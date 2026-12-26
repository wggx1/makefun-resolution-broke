# Entry program for a make.fun bounty.
"""Write the entry line to /output/entry.txt."""
import os

LINE = 'My resolution was to stop making resolutions—and I broke it by proudly announcing that on day one.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
