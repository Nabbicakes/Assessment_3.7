unsorted_array = ['M', 'A', 'R', 'K', 'O', 'Y', 'N', 'B', 'L', 'E', 'J']


sorted_array = unsorted_array.copy()

n = len(sorted_array)

for i in range(n):
    for j in range(0, n - i - 1):
        if sorted_array[j].lower() > sorted_array[j + 1].lower():
            sorted_array[j], sorted_array[j + 1] = sorted_array[j + 1], sorted_array[j]


print("FULL NAME: Mark Roy A. Nable Jr.")
print("\nUnsorted Array:", unsorted_array)
print("Sorted Array:  ", sorted_array)
