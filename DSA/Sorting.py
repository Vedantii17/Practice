# 1. Sort the following data using merge sort algorithm [28, 17, 44, 5, 10, 81, 11]

# def merge_sort(arr):
#     if len(arr) > 1:
#         mid = len(arr) // 2

#         left = arr[:mid]
#         right = arr[mid:]

#         merge_sort(left)
#         merge_sort(right)

#         i = j = k = 0

#         while i < len(left) and j < len(right):
#             if left[i] < right[j]:
#                 arr[k] = left[i]
#                 i += 1
#             else:
#                 arr[k] = right[j]
#                 j += 1
#             k += 1

#         while i < len(left):
#             arr[k] = left[i]
#             i += 1
#             k += 1

#         while j < len(right):
#             arr[k] = right[j]
#             j += 1
#             k += 1

# arr = [28, 17, 44, 5, 10, 81, 11]

# merge_sort(arr)

# print("Sorted array:", arr)

# OR

# comparisons = 0

# def merge_sort(arr):
#     global comparisons

#     if len(arr) > 1:
#         mid = len(arr) // 2

#         left = arr[:mid]
#         right = arr[mid:]

#         merge_sort(left)
#         merge_sort(right)

#         i = j = k = 0
        
#         while i < len(left) and j < len(right):
#             comparisons += 1

#             if left[i] < right[j]:
#                 arr[k] = left[i]
#                 i += 1
#             else:
#                 arr[k] = right[j]
#                 j += 1

#             k += 1
#         while i < len(left):
#             arr[k] = left[i]
#             i += 1
#             k += 1

#         while j < len(right):
#             arr[k] = right[j]
#             j += 1
#             k += 1

# arr = [28, 17, 44, 5, 10, 81, 11]

# print("Original Array:", arr)

# merge_sort(arr)

# print("Sorted Array:", arr)
# print("Total Comparisons:", comparisons)

# 2. Write a program to accept array elements from user and write a quick sort function to sort the array elements

# def quick_sort(arr):
#     if len(arr) <= 1:
#         return arr

#     pivot = arr[0]

#     left = [x for x in arr[1:] if x <= pivot]
#     right = [x for x in arr[1:] if x > pivot]

#     return quick_sort(left) + [pivot] + quick_sort(right)


# # Accept array elements from user
# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# print("Original Array:", arr)

# sorted_arr = quick_sort(arr)

# print("Sorted Array:", sorted_arr)

# OR


# swaps = 0
# partitions = 0

# def quick_sort(arr, low, high):
#     global swaps, partitions

#     if low < high:
#         partitions += 1

#         pivot = arr[high]
#         i = low - 1

#         for j in range(low, high):
#             if arr[j] <= pivot:
#                 i += 1

#                 if i != j:
#                     arr[i], arr[j] = arr[j], arr[i]
#                     swaps += 1

#         if i + 1 != high:
#             arr[i+1], arr[high] = arr[high], arr[i+1]
#             swaps += 1

#         pi = i + 1

#         quick_sort(arr, low, pi - 1)
#         quick_sort(arr, pi + 1, high)


# # Accept array elements from user
# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# print("Original Array:", arr)

# quick_sort(arr, 0, n - 1)

# print("Sorted Array:", arr)
# print("Total Number of Swaps:", swaps)
# print("Total Number of Partitions:", partitions)


# 3. Write a program to accept array elements from user and perform following operations 
         
    # a. Create Bubble_Sort Function to sort given array 


# def Bubble_Sort(arr):
#     n = len(arr)

#     for i in range(n):
#         for j in range(0, n-i-1):

#             if arr[j] > arr[j+1]:
#                 # Swap elements
#                 arr[j], arr[j+1] = arr[j+1], arr[j]

#     return arr


# # Accept array elements from user
# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# print("Original Array:", arr)

# Bubble_Sort(arr)

# print("Sorted Array:", arr)

 # b. Create Binary_Search  Function to search any elements in the data set

# def Binary_Search(arr, key):
#     low = 0
#     high = len(arr) - 1

#     while low <= high:
#         mid = (low + high) // 2

#         if arr[mid] == key:
#             return mid

#         elif arr[mid] < key:
#             low = mid + 1

#         else:
#             high = mid - 1

#     return -1


# n = int(input("Enter number of elements: "))

# arr = []

# for i in range(n):
#     num = int(input("Enter element: "))
#     arr.append(num)

# arr.sort()

# print("Sorted Array:", arr)

# key = int(input("Enter element to search: "))

# result = Binary_Search(arr, key)

# if result != -1:
#     print("Element found at position:", result + 1)
# else:
#     print("Element not found")

