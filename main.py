LINE = 'By Dec 31, 2027, AI agents will move more BTC than humans do by hand — and Bitcoin will close the year above $90,000.'

def main():
    assert 1 <= len(LINE) <= 200
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        import os
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)

if __name__ == "__main__":
    main()
