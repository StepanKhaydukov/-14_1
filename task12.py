def count_holes_letters(word: str) -> int:
    """Counts the number of letters with holes in a word"""
    letters_with_holes = {'a', 'b', 'd', 'e', 'g', 'o', 'p', 'q'}
    count = 0
    for char in word:
        if char in letters_with_holes:
            count += 1
    return count


def main() -> None:
    text = input().strip()
    words = text.split()

    holes_letters = {'a', 'b', 'd', 'e', 'g', 'o', 'p', 'q'}

    total_with_holes = 0
    total_without_holes = 0

    words_with_multiple_holes = []

    for word in words:
        holes_in_word = count_holes_letters(word)
        total_with_holes += holes_in_word
        total_without_holes += len(word) - holes_in_word

        if holes_in_word >= 2:
            words_with_multiple_holes.append(word)

    print(total_with_holes, total_without_holes)
    print(words_with_multiple_holes)


if __name__ == "__main__":
    main()