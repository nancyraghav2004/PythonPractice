# Finding minimum number in an array
def find_minimum(arr):
    if not arr:
        return None
    min_num = arr[0]
    # for num in arr[1:]:
    #     if num < min_num:
    #         min_num = num
    # return min_num, arr.index(min_num)
    for i, val in enumerate(arr[1:]):
        if val < min_num:
            min_num = val
    return min_num, arr.index(min_num)

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    min_num, index = find_minimum(arr)
    print(f"Minimum number is {min_num} at index {index}")