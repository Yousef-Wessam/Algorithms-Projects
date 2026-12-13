#include <algorithm>
#include <chrono>
#include <fstream>
#include <iostream>
#include <random>
#include <string>
#include <vector>

using namespace std;
using Clock = chrono::high_resolution_clock;

void insertionSort(vector<int>& a) {
    for (size_t i = 1; i < a.size(); ++i) {
        int key = a[i];
        int j = static_cast<int>(i) - 1;

        while (j >= 0 && a[j] > key) {
            a[j + 1] = a[j];
            --j;
        }
        a[j + 1] = key;
    }
}

void mergeParts(vector<int>& a, vector<int>& temp, int left, int mid, int right) {
    int i = left, j = mid + 1, k = left;

    while (i <= mid && j <= right) {
        if (a[i] <= a[j]) temp[k++] = a[i++];
        else temp[k++] = a[j++];
    }
    while (i <= mid) temp[k++] = a[i++];
    while (j <= right) temp[k++] = a[j++];

    for (int p = left; p <= right; ++p) a[p] = temp[p];
}

void mergeSortRecursive(vector<int>& a, vector<int>& temp, int left, int right) {
    if (left >= right) return;
    int mid = left + (right - left) / 2;
    mergeSortRecursive(a, temp, left, mid);
    mergeSortRecursive(a, temp, mid + 1, right);
    mergeParts(a, temp, left, mid, right);
}

void mergeSort(vector<int>& a) {
    if (a.empty()) return;
    vector<int> temp(a.size());
    mergeSortRecursive(a, temp, 0, static_cast<int>(a.size()) - 1);
}

vector<int> makeInput(int n, const string& type, mt19937& rng) {
    vector<int> a(n);
    if (type == "sorted") {
        for (int i = 0; i < n; ++i) a[i] = i;
    } else if (type == "reverse") {
        for (int i = 0; i < n; ++i) a[i] = n - i;
    } else {
        uniform_int_distribution<int> dist(0, n * 10);
        for (int& x : a) x = dist(rng);
    }
    return a;
}

template <typename SortFunction>
double averageTimeMs(const vector<int>& original, SortFunction sortFunction, int repetitions) {
    double totalMs = 0.0;
    for (int r = 0; r < repetitions; ++r) {
        vector<int> data = original; // Copy is intentionally outside the timed section.
        auto start = Clock::now();
        sortFunction(data);
        auto finish = Clock::now();
        totalMs += chrono::duration<double, milli>(finish - start).count();
        if (!is_sorted(data.begin(), data.end())) {
            cerr << "Sorting validation failed.\n";
            exit(1);
        }
    }
    return totalMs / repetitions;
}

int main() {
    const int repetitions = 10;
    const vector<string> inputTypes = {"sorted", "reverse", "random"};
    mt19937 rng(42); // Fixed seed makes the random input reproducible.

    ofstream out("results.csv");
    if (!out) {
        cerr << "Could not create results.csv\n";
        return 1;
    }
    out << "n,input_type,algorithm,average_time_ms\n";

    for (int n = 100; n <= 5000; n += 100) {
        for (const string& type : inputTypes) {
            vector<int> input = makeInput(n, type, rng);

            double insertionMs = averageTimeMs(
                input, [](vector<int>& v) { insertionSort(v); }, repetitions);
            double mergeMs = averageTimeMs(
                input, [](vector<int>& v) { mergeSort(v); }, repetitions);

            out << n << ',' << type << ",Insertion Sort," << insertionMs << '\n';
            out << n << ',' << type << ",Merge Sort," << mergeMs << '\n';
        }
        cout << "Finished n = " << n << '\n';
    }

    out.close();
    cout << "Done. Results saved in results.csv\n";
    return 0;
}
