# Reverse an Array

'''1.Using the built-in reverse() method'''
# arr = [1, 2, 3, 4, 5]
# arr.reverse()
# print(arr)

'''2.Using slicing'''
# arr = [1, 2, 3, 4, 5]
# reversed_arr = arr[::-1]
# print(reversed_arr)

'''3.Using a loop'''
# def reverse_array(arr):
#     reversed_arr = []
#     for i in range(len(arr) - 1, -1, -1):
#         reversed_arr.append(arr[i])
#     return reversed_arr

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     reversed_arr = reverse_array(arr)
#     print(f"Reversed array is {reversed_arr}")


'''4.Using the built-in reversed() function'''
# def reverse_array(arr):
#     return list(reversed(arr))

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     reversed_arr = reverse_array(arr)
#     print(f"Reversed array is {reversed_arr}")


'''5.Using recursion'''
# def reverse_array(arr):
#     if len(arr) == 0:
#         return []
#     else:
#         return [arr[-1]] + reverse_array(arr[:-1])  
    
# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     reversed_arr = reverse_array(arr)
#     print(f"Reversed array is {reversed_arr}")


'''6.Using two pointers'''
# def reverse_array(arr): 
#     left = 0
#     right = len(arr) - 1
#     while left < right:
#         arr[left], arr[right] = arr[right], arr[left]
#         left += 1
#         right -= 1
#     return arr

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     reversed_arr = reverse_array(arr)
#     print(f"Reversed array is {reversed_arr}")


'''7.Using the built-in sort() method with reverse=True'''
# def reverse_array(arr): 
#     arr.sort(reverse=True)
#     return arr

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     reversed_arr = reverse_array(arr)
#     print(f"Reversed array is {reversed_arr}")



'''8.Using the built-in sorted() function with reverse=True'''
# def reverse_array(arr):
#     return sorted(arr, reverse=True)    

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     reversed_arr = reverse_array(arr)
#     print(f"Reversed array is {reversed_arr}")


'''9.Using the built-in list() function with reversed()'''
# def reverse_array(arr):
#     return list(reversed(arr))  

# if __name__ == "__main__":
#     arr = list(map(int, input("Enter array elements: ").split()))
#     reversed_arr = reverse_array(arr)
#     print(f"Reversed array is {reversed_arr}")