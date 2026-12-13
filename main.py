import os

# Technique: corpse-loot Yelp review — star rating up front, three escalating player habits, spike-trap callback as the punchline.

LINE = "★☆☆☆☆ He looted my corpse for a health potion, drank it at full HP, then walked back into the same spike trap to check if it was still there."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
