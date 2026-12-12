import os


def main():
    tip = "Tip: Your new password cannot be your old password, which is rude, because you barely knew that one."
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(tip)


if __name__ == "__main__":
    main()
