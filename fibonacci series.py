a=0
b=1
print(a,b,end=" ")

while b<=100:
    c = a + b
    if c <= 100:
        print(c,end=" ")
    a=b
    b=c
