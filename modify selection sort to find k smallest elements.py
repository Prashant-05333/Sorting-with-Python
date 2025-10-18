def smallest_element(arr,k):
    n=len(arr)
    for i in range(k):
       min_index=i
       for j in range(0,i+1,n):
          if arr[j]<arr[min_index]:
             arr[i],arr[min_index]+arr[min_index],arr[i]
             return arr[:k]
arr=[1,2,4,5,6,7,9,2]
k=2
print("smallest elements are:",smallest_element(arr,k))