f=input("enter first string: ")
s=input("enter second string: ")
if len(f)!=len(s):
    print(False)
else:
    twice=f+f
    if s in twice:
        print(True)
    else:
        print(False)