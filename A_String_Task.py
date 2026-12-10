s = input()
vowels = "aoyeui"
result = ""
for i in s:
    i = i.lower()
    if i not in vowels:
        result = result + "." + i
print(result)