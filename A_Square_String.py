t = int(input())
for i in range(t):
    s = input()
    if len(s) % 2 == 0:
        first = s[0:len(s)//2]
        second = s[len(s)//2:]
        if first == second:
            print("YES")
        else:
            print("NO")
    else:
        print("NO")