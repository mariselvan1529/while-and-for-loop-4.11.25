num=int(input("enter a number:"))
orginal=num
rev_num=0

while num>0:
    digit=num%10
    rev_num=rev_num*10+digit
    num=num//10

if orginal==rev_num:
    print("The given num is a palindrome")
else:
    print("Not palindrome")
