import csv
from collections import defaultdict
import matplotlib.pyplot as plt

data = defaultdict(list)
with open("results.csv", newline="") as f:
    for row in csv.DictReader(f):
        key = (row["input_type"], row["algorithm"])
        data[key].append((int(row["n"]), float(row["average_time_ms"])))

fig, axes = plt.subplots(1, 3, figsize=(15, 4.5))
for ax, input_type in zip(axes, ["sorted", "random", "reverse"]):
    for algorithm in ["Insertion Sort", "Merge Sort"]:
        points = sorted(data[(input_type, algorithm)])
        ax.plot([p[0] for p in points], [p[1] for p in points], label=algorithm)
    ax.set_title(input_type.capitalize() + " input")
    ax.set_xlabel("Number of elements (n)")
    ax.set_ylabel("Average runtime (ms)")
    ax.grid(True, alpha=0.3)
    ax.legend()
fig.suptitle("Insertion Sort vs Merge Sort")
fig.tight_layout()
fig.savefig("runtime_comparison.png", dpi=180)
print("Saved runtime_comparison.png")
