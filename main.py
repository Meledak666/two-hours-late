import os

TEXT = "Sorry Ms. Lee, I dreamed I'd texted you at 8:02 and you'd forgiven me. Woke 10:07 in yesterday's shirt, unforgiven. ETA 10:35, staying late."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
