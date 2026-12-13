# Word Ladder Solver

## Project idea
Transform a start word into a target word by changing exactly one letter at a time. Every intermediate word must exist in the supplied word list. The program uses **Breadth-First Search (BFS)** to find a shortest ladder.

This is the beginner-level **Word Ladder** project shown in the Graph lecture.

## Requirements
- Python 3
- No external libraries

## Run
```bash
python main.py
```
Try `cat` as the start word and `dog` as the target word.

## How it works
1. Put the start word in a queue as the first path.
2. Remove the oldest path from the queue.
3. Generate words that differ by exactly one letter.
4. Add valid, unvisited words to the queue.
5. When the target is reached, return the path.

BFS explores paths in increasing number of transformations, so the first path reaching the target is shortest.

## Complexity
Let V be the number of valid words and E the number of one-letter transformations between them:
- BFS time: O(V + E) when the word graph is already constructed.
- BFS space: O(V) for the queue and visited set.
- This implementation generates possible one-letter changes as it searches; each expanded word tries 25 letters at each character position.

## Files
- `main.py` — program and BFS implementation.
- `test_word_ladder.py` — automated tests.
- `test_results.txt` — test output.
- `word_ladder_report.pdf` — project report.
- `demo_script.md` — short demonstration plan.
