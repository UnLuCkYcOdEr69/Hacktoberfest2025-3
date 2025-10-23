def printLeaders(arr, n):
    ans = []
    for i in range(n):
        leader = True

        for j in range(i+1, n):
            if arr[j] > arr[i]:
                leader = False
                break
        if leader:
            ans.append(arr[i])
    return ans

arr = [3,1,1,5]
n = len(arr)
ans = printLeaders(arr, n)

for i in range(len(ans)):
    print(ans[i], end=" ")
print()
