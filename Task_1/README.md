# Insertion Sort Analysis

## Project goal
Implement Insertion Sort, measure its running time for sorted, reverse-sorted, and random inputs (n = 100 to 5000), plot the results, and compare it with Merge Sort.

## Files
- `main.cpp`: C++ implementation of Insertion Sort and Merge Sort; creates benchmark data.
- `results.csv`: measured results from the included run.
- `plot_results.py`: creates runtime graphs from `results.csv`.
- `insertion_sort_analysis.pdf`: report explaining the algorithm, complexity, experiment, results, and conclusion.
- `runtime_comparison.png`: generated graph.

## Requirements
- A C++ compiler supporting C++11 or newer (g++, clang++, or Visual Studio).
- Python 3 and Matplotlib only if you want to regenerate the graph.

## Run
### Windows (MinGW g++)
```bash
g++ -O2 -std=c++11 main.cpp -o benchmark.exe
benchmark.exe
```

### Linux / macOS
```bash
g++ -O2 -std=c++11 main.cpp -o benchmark
./benchmark
```

The program writes `results.csv` in the same folder. It tests sizes from 100 through 5000 in steps of 100, using 10 repetitions per case. The fixed random seed makes the random test reproducible.

### Regenerate the graph
```bash
python -m pip install matplotlib
python plot_results.py
```

## Complexity summary
| Case | Insertion Sort time |
|---|---|
| Best (already sorted) | O(n) |
| Average (random input) | O(n^2) |
| Worst (reverse sorted) | O(n^2) |
| Auxiliary space | O(1) |

Merge Sort runs in O(n log n) time in best, average, and worst cases, and uses O(n) auxiliary space.
