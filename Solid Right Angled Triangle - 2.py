n = int(input())

for i in range(1, n + 1):
    spaces = 2 * (n - i)
    star = i
    row = spaces * " " + star * "* "
    print(row)