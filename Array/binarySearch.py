#Binary Search
#Binary Search only works on a sorted array

def binary_search(arr, target):
    left, right = 0, len(arr) - 1 # left is the starting index and right is the ending index of the array

    while left <= right:
        mid = left + (right - left) // 2 #right - left is used to avoid overflow in case of large numbers
    
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    target = int(input("Enter target element:"))
    print(binary_search(arr, target))
