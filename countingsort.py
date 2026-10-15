def counting_sort(arr):
    res = []
    mx = arr[0]

    for i in arr:
        if i > mx:
            mx = i

    ls = [0] * (mx + 1)

    for i in arr:
        ls[i] += 1

    for i in range(len(ls)):
        for j in range(ls[i]):
            res.append(i)

    return res


arr = [1, 2, 3, 1, 0, 0, 0, 1, 4, 5, 5]
print(counting_sort(arr))
