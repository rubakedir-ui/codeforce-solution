t = int(input())
for i in range(t):
    b = input()
    a = b[0:2]
    for j in range(3, len(b), 2):
        a += b[j]
    print(a)