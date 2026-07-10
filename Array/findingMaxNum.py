# Finding maximum number in an array

def find_maximum(arr):
    if not arr:
        return None
    max_num = arr[0]
    # for num in arr[1:]:
    #     if num > max_num:
    #         max_num = num
    # return max_num
    for i, val in enumerate(arr[1:]): # I personally do not think we need to use enumerate here, but it is used to get the index of the maximum number in the array.
        if val > max_num:
            max_num = val
    return max_num, arr.index(max_num)

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements:").split()))
    max_num, index = find_maximum(arr)
    print(f"Maximum number is {max_num} at index {index}")