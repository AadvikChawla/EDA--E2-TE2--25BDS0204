text=input("Enter string: ")
k=int(input("Enter shift: "))
result=""
for ch in text:
    if 'a'<=ch<='z':
        new_char=chr((ord(ch)-ord('a')+k)%26+ord('a'))
        result+=new_char
    else:
        result+=ch
print(result)