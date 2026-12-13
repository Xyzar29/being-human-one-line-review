import os

LINE = "One star for thumbs, one for dogs; minus three for biting my cheek, forgetting why I entered rooms, and paying rent to sleep: ★★☆☆☆"

def main() -> None:
    # Kit gate: one sentence, <=25 words, <=180 chars, closing star rating.
    assert len(LINE) <= 180 and len(LINE.split()) <= 25
    assert LINE.endswith("★★☆☆☆")
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
