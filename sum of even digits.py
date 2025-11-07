num=int(input("enter a number:"))
even=0
while num>0:
    digit=num%10
    if digit%2==0:
        even+=digit
    num//=10
print(f"the even_num is:",even)
