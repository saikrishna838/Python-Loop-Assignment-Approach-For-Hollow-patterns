n = int(input())

for i in range(1, n + 1):
    spaces = (n - i)
    stars = i
    row = " " * spaces + "* " * stars
    print(row)
for i in range(1, n):
    if i ==  (n - 1):
        spaces = n-1
        row = " " * spaces + "*"
    else:  
        spaces1 = i
        spaces2 = 2 * ((n - i) - 2)
        row = " " * spaces1 + "* " + " " * spaces2 + "*"
    print(row)