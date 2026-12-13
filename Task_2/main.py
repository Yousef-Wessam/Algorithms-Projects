import csv
from pathlib import Path
from time import perf_counter

def read_prices(path):
    with open(path, newline="", encoding="utf-8") as f:
        prices = [float(row["price"]) for row in csv.DictReader(f)]
    if len(prices) < 2:
        raise ValueError("At least two prices are required.")
    return prices

def divide_and_conquer(prices):
    # A consecutive sum of daily changes equals a buy-to-sell profit.
    changes = [prices[i] - prices[i-1] for i in range(1, len(prices))]

    def solve(left, right):
        if left == right:
            return changes[left], left, left
        mid = (left + right) // 2
        L = solve(left, mid)
        R = solve(mid + 1, right)

        total, best_left, i = 0.0, float("-inf"), mid
        for k in range(mid, left - 1, -1):
            total += changes[k]
            if total > best_left:
                best_left, i = total, k

        total, best_right, j = 0.0, float("-inf"), mid + 1
        for k in range(mid + 1, right + 1):
            total += changes[k]
            if total > best_right:
                best_right, j = total, k

        C = (best_left + best_right, i, j)
        return max(L, R, C, key=lambda x: x[0])

    profit, start, end = solve(0, len(changes)-1)
    return (0.0, None, None) if profit <= 0 else (profit, start, end + 1)

def linear_scan(prices):
    low, low_day = prices[0], 0
    best, buy, sell = 0.0, None, None
    for day in range(1, len(prices)):
        gain = prices[day] - low
        if gain > best:
            best, buy, sell = gain, low_day, day
        if prices[day] < low:
            low, low_day = prices[day], day
    return best, buy, sell

def describe(result):
    profit, buy, sell = result
    return "No profitable trade" if buy is None else (
        f"Buy day {buy+1}, sell day {sell+1}, profit = {profit:.2f}")

def main():
    prices = read_prices(Path(__file__).with_name("prices.csv"))
    start = perf_counter(); dc = divide_and_conquer(prices)
    dc_ms = (perf_counter()-start)*1000
    start = perf_counter(); linear = linear_scan(prices)
    linear_ms = (perf_counter()-start)*1000
    assert abs(dc[0]-linear[0]) < 1e-9, "Algorithms disagree"
    output = (f"Days: {len(prices)}\\n"
              f"Divide and conquer: {describe(dc)}\\n"
              f"Linear scan: {describe(linear)}\\n"
              f"Divide-and-conquer: {dc_ms:.4f} ms\\n"
              f"Linear scan: {linear_ms:.4f} ms")
    print(output)
    Path(__file__).with_name("results.txt").write_text(output+"\\n", encoding="utf-8")

if __name__ == "__main__":
    main()
