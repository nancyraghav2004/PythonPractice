# Count Negative Numbers in an Array

def count_negative(arr):
    count = 0
    for num in arr:
        if num < 0:
            count += 1
    return count

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    negative_count = count_negative(arr)
    print(f"Count of negative numbers is {negative_count}")