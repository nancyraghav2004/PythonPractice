# Checking if Araay is sorted or not

'''For small no to big always'''
# def is_sorted(arr):
#     for i in range(len(arr) - 1):
#         if arr[i] > arr[i + 1]:
#             return False
#     return True 

def is_sorted(arr):
    ascending = True
    descending = True

    for i in range(len(arr) - 1):
        if arr[i] > arr[i + 1]:
            ascending = False

        if arr[i] < arr[i + 1]:
            descending = False

    return ascending or descending

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    if is_sorted(arr):
        print("The array is sorted.")
    else:
        print("The array is not sorted.")