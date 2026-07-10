# Second Smallest Number in an Array

def second_smallest(arr):
    if len(arr) < 2:
        return None
    first = second = float('inf') # Initialize first and second to positive infinity
    for num in arr:
        if num < first:
            second = first
            first = num
        elif first < num < second:
            second = num
    return second if second != float('inf') else None

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    second_smallest_num = second_smallest(arr)
    if second_smallest_num is not None:
        print(f"Second smallest num is {second_smallest_num}")
    else:
        print("There is no second smallest number in the array.")