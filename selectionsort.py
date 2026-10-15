def selection_sort(arr):
    for i in range(len(arr)):
        min_idx=i
        for j in range(i+1,len(arr)):
            if arr[j]<arr[min_idx]:
                arr[j],arr[min_idx]=arr[min_idx],arr[j]

    return arr


arr=[2,1,4,1,5,3]
print(selection_sort(arr))
