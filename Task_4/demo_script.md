# Five-minute demo plan

1. Explain the goal: change one letter at a time to transform the start word into the target.
2. Explain that each valid word is a vertex and a one-letter change is an edge.
3. Explain why BFS finds a shortest path: it explores paths by number of changes.
4. Run `python main.py` and enter `cat`, then `dog`.
5. Show the resulting ladder and count the transformations.
6. Run the tests with `python -m unittest -v`.
