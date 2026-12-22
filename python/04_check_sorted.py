arr = [1, 2, 3, 4, 5]
is_sorted = True

for i in range(len(arr) -1 ):
    if arr[i+1] < arr[i]:
        is_sorted = False


print(is_sorted)


        

