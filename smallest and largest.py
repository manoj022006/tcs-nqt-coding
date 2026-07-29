def find_largest_smallest(arr):
    largest = smallest = arr[0]
    for num in arr[1:]:
        if num > largest:
                largest = num
        elif num < smallest:
                smallest = num
        return largest, smallest

arr = [12, 45, 2, 41, 31, 10, 8, 6, 4]
largest, smallest = find_largest_smallest(arr)
print("Largest:", largest)
print("Smallest:", smallest)