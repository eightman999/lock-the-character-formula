import os

TEXT = "Lock sheet: Character MIO, 12, bob cut, red hoodie, one star earring. Repeat her full description in every prompt, keep seed and voice ID fixed, change only scene and pose."


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
