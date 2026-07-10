# Count Odd Numbers in an Array

def count_odd(arr):
    count = 0
    for num in arr:
        if num % 2 != 0:
            count += 1
    return count

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    odd_count = count_odd(arr)
    print(f"Count of odd numbers is {odd_count}")