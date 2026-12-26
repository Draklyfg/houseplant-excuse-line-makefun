import os

# One sentence, written to entry.txt without a trailing newline.

ENTRY = (
    "I did not die of thirst; after nine days staring at a full watering "
    "can just beyond my longest leaf, I resigned as furniture."
)


def main():
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
