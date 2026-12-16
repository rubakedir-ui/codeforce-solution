t=int(input())
for i in range(t):
    s=list(input())
    count=0
    if s[0]=="u":
        s[0]="s"
        count+=1
    if s[-1]=="u":
        s[-1]="s"
        count+=1
    for i in range(len(s)-1):
        if s[i]=="u" and s[i+1]=="u":
            s[i+1]="s" 
            count+=1
    print(count)