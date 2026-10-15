def bubble(arr):
    
    for i in range(len(arr)):
        swapped=False
        for j in range(len(arr)-i-1):
            
            if arr[j]>arr[j+1]:
                c=arr[j+1]
                arr[j+1]=arr[j]
                arr[j]=c
                swapped=True
        if not swapped:
            break
    return arr
ls=[3,5,1,4]
print(bubble(ls))