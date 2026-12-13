from collections import deque
import string


def one_letter_apart(word1, word2):
    """Return True when the words differ in exactly one position."""
    differences = sum(a != b for a, b in zip(word1, word2))
    return len(word1) == len(word2) and differences == 1


def word_ladder(start, target, word_list):
    """Find the shortest transformation using BFS."""
    start = start.lower()
    target = target.lower()
    words = {word.lower() for word in word_list if len(word) == len(start)}

    if len(start) != len(target):
        return None
    if start == target:
        return [start]
    if target not in words:
        words.add(target)

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == target:
            return path

        for i in range(len(current)):
            for letter in string.ascii_lowercase:
                if letter == current[i]:
                    continue
                candidate = current[:i] + letter + current[i + 1:]

                if candidate in words and candidate not in visited:
                    visited.add(candidate)
                    queue.append(path + [candidate])

    return None


def main():
    # A small built-in dictionary keeps the project easy to run.
    dictionary = {
        "cat", "cot", "cog", "dog", "dot", "dat",
        "bat", "bag", "bog", "log", "lot", "hot",
        "hat", "had", "bad", "bed", "bet", "get"
    }

    print("===== WORD LADDER SOLVER =====")
    print("Change one letter at a time to reach the target word.")
    start = input("Start word (example: cat): ").strip().lower()
    target = input("Target word (example: dog): ").strip().lower()

    if not start.isalpha() or not target.isalpha():
        print("Please enter words containing letters only.")
        return
    if len(start) != len(target):
        print("Start and target words must have the same length.")
        return

    result = word_ladder(start, target, dictionary)

    if result:
        print("\\nShortest ladder:")
        print(" -> ".join(result))
        print(f"Number of transformations: {len(result) - 1}")
    else:
        print("No ladder was found using the current word list.")
        print("Try words from the built-in dictionary shown in main.py.")


if __name__ == "__main__":
    main()
