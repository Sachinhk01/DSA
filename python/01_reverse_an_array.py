num = [1, 2, 3, 4, 5]
n = len(num)

arr = []

for i in range(n-1 , -1 , -1):
    arr.append(num[i])

print(arr)