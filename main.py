import os

LINE = (
    'I glow on at 3 a.m. She eats cold fried rice from the box, '
    'mumbling "Leftovers expire at midnight." '
    'At breakfast the cat takes the fall. The cat ate none.'
)

def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
