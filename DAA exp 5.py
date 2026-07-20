import random
import matplotlib.pyplot as plt

comparison_count = 0

# ---------------- Divide and Conquer ----------------
def min_max_dc(arr, low, high):
    global comparison_count

    # Base case: one element
    if low == high:
        return arr[low], arr[low]

    # Base case: two elements
    if high == low + 1:
        comparison_count += 1
        if arr[low] < arr[high]:
            return arr[low], arr[high]
        else:
            return arr[high], arr[low]

    # Divide
    mid = (low + high) // 2

    lmin, lmax = min_max_dc(arr, low, mid)
    rmin, rmax = min_max_dc(arr, mid + 1, high)

    # Combine
    comparison_count += 1
    overall_min = lmin if lmin < rmin else rmin

    comparison_count += 1
    overall_max = lmax if lmax > rmax else rmax

    return overall_min, overall_max


# ---------------- Naive Method ----------------
def min_max_naive(arr):

    mn = arr[0]
    mx = arr[0]
    comps = 0

    for x in arr[1:]:

        comps += 1
        if x < mn:
            mn = x

        comps += 1
        if x > mx:
            mx = x

    return mn, mx, comps


# ---------------- Example ----------------

arr = [3, 1, 7, 4, 9, 2, 8, 5, 6, 0]

comparison_count = 0

mn, mx = min_max_dc(arr, 0, len(arr) - 1)

dc_comps = comparison_count

_, _, naive_comps = min_max_naive(arr)

print("Array:", arr)
print("Minimum:", mn)
print("Maximum:", mx)
print("Divide & Conquer Comparisons:", dc_comps)
print("Naive Comparisons:", naive_comps)

# ---------------- Performance Analysis ----------------

sizes = [10, 100, 1000, 10000]

dc_values = []
naive_values = []
formula_values = []

print("\n{:>8} {:>12} {:>14} {:>16}".format(
    "Size", "DC", "Naive", "Formula"))

print("-" * 60)

for size in sizes:

    arr = [random.randint(1, 10000) for _ in range(size)]

    comparison_count = 0

    min_max_dc(arr, 0, len(arr) - 1)

    dc = comparison_count

    _, _, naive = min_max_naive(arr)

    formula = (3 * size) // 2 - 2

    dc_values.append(dc)
    naive_values.append(naive)
    formula_values.append(formula)

    print("{:>8} {:>12} {:>14} {:>16}".format(
        size, dc, naive, formula))

# ---------------- Graph ----------------

plt.figure(figsize=(8,5))

plt.plot(sizes, dc_values, marker='o', linewidth=2,
         label="Divide & Conquer")

plt.plot(sizes, naive_values, marker='s', linewidth=2,
         label="Naive")

plt.plot(sizes, formula_values, marker='^', linewidth=2,
         label="Theoretical Formula")

plt.title("Min-Max Algorithm Comparison")

plt.xlabel("Input Size")

plt.ylabel("Number of Comparisons")

plt.grid(True)

plt.legend()

plt.show()