import os

# Revised note: courtesy first, then the receipt — cracked soil, the ring
# left by the watering can, and a "tomorrow" remembered for nine days.
ENTRY = (
    "Do sit down — my soil has cracked around the ring your watering can "
    "left when you promised 'tomorrow,' nine days ago."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
