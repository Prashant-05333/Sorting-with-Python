#number of swaps made in bubble sort
def bubble_sort_with_swaps_count(arr):
    n=len(arr)
    swap_count=0
    for i  in range(n):
        for j in range(0,n-i-1):
            if arr[j]>arr[j+1]:
                arr[j],arr[j+1]=arr[j+1],arr[j]
                swap_count+= 1
    return arr,swap_count
arr=[5,1,4,2,8]
sorted_arr,swaps=bubble_sort_with_swaps_count(arr)
print("sorted array:",sorted_arr)
print("number of swaps made:",swaps)

