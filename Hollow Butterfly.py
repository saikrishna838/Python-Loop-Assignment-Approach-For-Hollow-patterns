n = int(input())

for i in range(1, n + 1):
    if i == 1:
        spaces = 2 * ((n - i) + (n - i))
        row = "* " + " " * spaces + "*"
    else:
        spaces1 = 2 * (i - 2)
        spaces2 = 2 * ((n - i) + (n - i))
        spaces3 = 2 * (i - 2)
        row = "* " + " " * spaces1 + "* " + " " * spaces2 + "* " + " " * spaces3 + "*"
    print(row)
for i in range(1, n + 1):
    if i == n:
        spaces = 2 * ((i - 1) + (i - 1))
        row = "* " + " " * spaces + "*"
    else:
        spaces1 = 2 * ((n - i) -1)
        spaces2 = 2 * ((i - 1) + (i - 1))
        spaces3 = 2 * ((n - i) -1)
        row = "* " + " " * spaces1 + "* " + " " * spaces2 + "* " + " " * spaces3 + "*"
    print(row)