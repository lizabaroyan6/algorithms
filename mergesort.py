def merge_sort(arr):
    if len(arr)<=1:
        return arr
    middle=len(arr)//2
    left=arr[:middle]
    right=arr[middle:]
    left=merge_sort(left)
    right=merge_sort(right)
    return merge(left,right)

def merge(left,right):
    i=j=0
    res=[]
    while i<len(left) and j<len(right):
        if left[i]<right[j]:
            res.append(left[i])
            i+=1
        else:
            res.append(right[j])
            j+=1

    res.extend(left[i:])
    res.extend(right[j:])

    return res

num=[9,0,7,8,10,1,2,3]
print(merge_sort(num))