#sort an array in descending order using bubble sort algorithm
def bubble_sort_descending(arr):
    n=len(arr)
    for i  in range(n):
        for j in range(0,n-i-1):
            if arr[j]<arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
    return arr
arr=[5,2,9,1,5,6]
sorted_arr=bubble_sort_descending(arr)
print("sorted array in descending order:",sorted_arr)

