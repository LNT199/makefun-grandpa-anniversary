ENTRY = "Your grandma changed the Wi-Fi password to our anniversary. Three guesses left, then she changes the locks."


def main():
    print(ENTRY)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        pass


if __name__ == "__main__":
    main()
