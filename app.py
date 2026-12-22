nums = [1, 2, 3]

count = 0
is_check  = True

for i in range(len(nums) - 1):
    if nums[i] > nums[i+1]:
        count += 1



if nums[-1] > nums[0]:
    count += 1
    

if count <= 1:
    is_check = True
else:
    is_check = False

print(is_check)
    