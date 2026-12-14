n=int(input())
count=0
Max=0
for i in range (n):
    a , b=map(int , input().split())
    count= count-a+b
    Max=max(Max , count)
print(Max)