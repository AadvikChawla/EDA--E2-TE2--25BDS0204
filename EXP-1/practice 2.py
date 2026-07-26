n=int(input("enter any number"))
num=n
m=0
while n>0:
    x=n%10
    m=m*10+x
    n//=10
if num==m:
    print("palindrome")
else:
    print("not a palindrome")