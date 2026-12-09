s = input()
count = 0
for i in range(len(s)):
    if i == 0:
        count = 1
    elif s[i] == s[i-1]:
        count += 1
    else:
        count = 1
    if count >= 7:
        break
if count >= 7:
    print("YES")
else:
    print("NO")