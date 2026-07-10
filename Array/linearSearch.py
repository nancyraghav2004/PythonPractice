# Linear Search Algorithm

def linear_search(arr, target):
    for i, val in enumerate(arr):
        if val == target:
            return i
    return -1


if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements:").split()))
    target = int(input("Enter target element:"))
    print(linear_search(arr, target))


# Enumerate gives both the index and the value of array
# arr = [1, 2, 3, 4, 5]
# for i in enumerate(arr):
    # print(f"Index: {i[0]}, Value: {i[1]}")
    # print(f"Index: {i[0]}, Value: {arr[i[0]]}")

# for i, val in enumerate(arr):
#     print(f"Index: {i}, Value: {val}")

#map() applies a function to every item.
# arr = ["1", "2", "3", "4", "5"]
# result = map(float, arr)
# print(list(result))


