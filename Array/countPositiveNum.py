# Count Positive Numbers in an Array

def count_positive(arr):
    count = 0
    for num in arr:
        if num > 0:
            count += 1
    return count

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    positive_count = count_positive(arr)
    print(f"Count of positive numbers is {positive_count}")