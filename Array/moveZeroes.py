# Move zeroes to the end of the array while maintaining the relative order of the non-zero elements.
# def move_zeroes(arr):
#     n = len(arr)
#     if n == 0:
#         return arr # Return the empty array as is
#     # Use two pointers to move non-zero elements to the front
#     write_index = 0
#     for read_index in range(n):
#         if arr[read_index] != 0:
#             arr[write_index] = arr[read_index]
#             write_index += 1
#     # Fill the remaining positions with zeros
#     while write_index < n:
#         arr[write_index] = 0
#         write_index += 1
#     return arr

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     moved_arr = move_zeroes(arr)
#     print("Array after moving zeroes to the end:", moved_arr)

'''2. Move zeroes to the end of the array using list comprehension'''
# def move_zeroes_comprehension(arr):
#     non_zeroes = [x for x in arr if x != 0]
#     zeroes = [0] * (len(arr) - len(non_zeroes))
#     return non_zeroes + zeroes

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     moved_arr = move_zeroes_comprehension(arr)
#     print("Array after moving zeroes to the end:", moved_arr)

'''3. Move zeroes to the end of the array using filter() and lambda'''  
# def move_zeroes_filter(arr):
#     non_zeroes = list(filter(lambda x: x != 0, arr))
#     zeroes = [0] * (len(arr) - len(non_zeroes))
#     return non_zeroes + zeroes


# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     moved_arr = move_zeroes_filter(arr)
#     print("Array after moving zeroes to the end:", moved_arr)

'''4. Move zeroes to the end of the array using numpy'''
# import numpy as np
# def move_zeroes_numpy(arr):
#     arr = np.array(arr)
#     non_zeroes = arr[arr != 0]
#     zeroes = np.zeros(len(arr) - len(non_zeroes))
#     return np.concatenate([non_zeroes, zeroes])

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split())) 