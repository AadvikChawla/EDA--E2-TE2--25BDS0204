s=input("enter string: ").strip().lower()
count=0
for i in s:
    if i in "aeiou":
        count+=1
print(f"no. of vowels is {count}")