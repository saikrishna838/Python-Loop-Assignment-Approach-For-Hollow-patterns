n = int(input())

for i in range(1, n  + 1):
    if i == 1:
        spaces = " " * (2 * (n - i))  
        row = spaces + str(i)
    else:
        spaces1 = 2 * (n - i)
        nums = i 
        spaces2 = 2 * (i - 2)
        row = " " * spaces1 + (str(nums) + " ") + " " * spaces2 + str(nums) 
    print(row)
for i in range(2, n):
    spaces1 = 2 * i 
    nums = n - i
    spaces2 =  n - (i - 1)
    row = " " * spaces + str(nums) * nums + 
    print(row)