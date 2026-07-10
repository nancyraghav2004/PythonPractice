# Count Frequency of Elements in an Array

def count_frequency(arr):
    frequency = {}
    for num in arr:
        if num in frequency:
            frequency[num] += 1
        else:
            frequency[num] = 1
    return frequency    

if __name__ == "__main__":
    arr = list(map(int, input("Enter array elements: ").split()))
    freq_dict = count_frequency(arr)
    print("Frequency of elements in the array:")
    for num, freq in freq_dict.items():
        print(f"{num}: {freq}")