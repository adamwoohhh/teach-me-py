from sys import argv

def normalize_word(word: str) -> str:
    return word.lower().strip('.,!?";()')

def count_words(words: list[str]) -> dict[str, int]:
    word_count = {}
    for raw_word in words:
        word = normalize_word(raw_word)
        if not word:
            continue
        if word not in word_count:
            word_count[word] = 0
        word_count[word] += 1
    return word_count

def build_report(word_count: dict[str, int]) -> str:
    if not word_count:
        return "No words provided."

    lines = ["Word Count"]
    for word, count in sorted(word_count.items()):
        lines.append(f"{word}: {count}")
    return "\n".join(lines)


def main():
    words = argv[1:]
    word_count = count_words(words)
    report = build_report(word_count)
    print(report)

if __name__ == "__main__":
    main()