def sum_positive_elements(arr):
    """Сума додатних елементів масиву"""
    s = 0
    for x in arr:
        if x > 0:
            s += x
    return s


def product_between_min_max_abs(arr):
    """Добуток елементів між min і max за модулем"""
    max_abs_index = 0
    min_abs_index = 0

    for i in range(1, len(arr)):
        if abs(arr[i]) > abs(arr[max_abs_index]):
            max_abs_index = i
        if abs(arr[i]) < abs(arr[min_abs_index]):
            min_abs_index = i

    start = min(max_abs_index, min_abs_index) + 1
    end = max(max_abs_index, min_abs_index)

    if start >= end:
        return 1

    product = 1
    for i in range(start, end):
        product *= arr[i]

    return product


def sort_descending(arr):
    """Сортує масив за спаданням (метод вибору)"""
    n = len(arr)
    for i in range(n - 1):
        max_index = i
        for j in range(i + 1, n):
            if arr[j] > arr[max_index]:
                max_index = j
        arr[i], arr[max_index] = arr[max_index], arr[i]

n = int(input("Кількість елементів масиву"))
array = []

for i in range(n):
    array.append(float(input(f"Елемент {i + 1}: ")))

sum_positive = sum_positive_elements(array)
product = product_between_min_max_abs(array)

sort_descending(array)

print("\nСума додатних елементів:", sum_positive)
print("Добуток елементів між min та max за модулем:", product)
print("Відсортований масив за спаданням:", array)
