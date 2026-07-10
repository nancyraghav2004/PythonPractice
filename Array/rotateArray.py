'''1. Rotating an array to the left'''
# def rotate_array(arr):
#     n = len(arr)
#     if n == 0:
#         return arr  # Return the empty array as is
#     first_element = arr[0]
#     for i in range(1, n):
#         arr[i - 1] = arr[i]
#     arr[n - 1] = first_element
#     return arr


'''2. Rotating an array to the right'''
# def rotate_array(arr):
#     n = len(arr)
#     if n == 0:
#         return arr  # Return the empty array as is
#     last_element = arr[-1]
#     for i in range(n, 1, -1):
#         arr[i - 1] = arr[i - 2]
#     arr[0] = last_element  
#     return arr

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     rotated_arr = rotate_array(arr)
#     print("Rotated array:", rotated_arr)


'''3. Rotating an array by k positions to the left'''
# def rotate_array_left(arr, k):
#     n = len(arr)
#     if n == 0:
#         return arr
#     k = k % n  # Handle cases where k is larger than the array length
#     return arr[k:] + arr[:k]   

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     k = int(input("Enter the number of positions to rotate left: "))
#     rotated_arr = rotate_array_left(arr, k)
#     print("Rotated array:", rotated_arr)

'''4. Rotating an array by k positions to the right'''
# def rotate_array_right(arr, k):
#     n = len(arr)
#     if n == 0:
#         return arr
#     k = k % n  # Handle cases where k is larger than the array length
#     return arr[-k:] + arr[:-k]

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     k = int(input("Enter the number of positions to rotate right: "))
#     rotated_arr = rotate_array_right(arr, k)
#     print("Rotated array:", rotated_arr)


#General term :- [start:end]
# [start:end:step]
# For ex:- 
#   0 1 2 3 4 Normal indexing
# [1 2 3 4 5] Array
# -5 -4 -3 -2 -1 Negative indexing