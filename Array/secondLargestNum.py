# Second Largest Number in an Array

def second_largest(arr):
    if len(arr) < 2:
        return None
    first = second = float('-inf') # Initialize first and second to negative infinity
    for num in arr:
        if num > first:
            second = first
            first = num
        elif first > num > second:
            second = num
    return second if second != float('-inf') else None

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    second_largest_num = second_largest(arr)
    if second_largest_num is not None:
        print(f"Second largest num is {second_largest_num}")
    else:
        print("There is no second largest number in the array.")