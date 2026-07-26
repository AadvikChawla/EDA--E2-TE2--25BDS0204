s=input("Enter a sentence: ")
w=s.split()
longest=w[0]
for i in w:
    if len(i)>len(longest):
        longest=i
print("Longest word:",longest)