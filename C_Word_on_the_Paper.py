
t = int(input())
for i in range(t):
    grid = []
    for i in range(8):
        row = input()
        grid.append(row)
    word = ""
    for i in range(8):
        for j in range(8):
            if grid[i][j] != ".":
                word = word + grid[i][j]
    print(word)

