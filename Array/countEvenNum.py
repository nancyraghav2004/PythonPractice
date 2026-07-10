# Count Even Numbers in an Array

def count_even(arr):
    count = 0
    for num in arr:
        if num % 2 == 0:
            count += 1
    return count

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    even_count = count_even(arr)
    print(f"Count of even numbers is {even_count}")