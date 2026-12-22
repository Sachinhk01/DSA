


def function():
    num = [10, 20, 30, 40, 50]
    sum = num[0]
    high = 0
    for i in range(len(num)):
        if sum < num[i]:
            sum = num[i]
    for j in range(len(num)):
        if sum > num[j] and high < num[j]:
           high = num[j]

    print(high)

function()