# Largest Even Number in Array

def largest_even(arr):
    largest = None
    for num in arr:
        if num % 2 == 0:  # Check if the number is even
            if largest is None or num > largest:
                largest = num
    return largest

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    largest_even_num = largest_even(arr)
    if largest_even_num is not None:
        print(f"Largest even num is {largest_even_num}")
    else:
        print("There is no even number in the array.")