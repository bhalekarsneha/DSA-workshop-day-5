#check the pallindromic list
#input====== [1,2,3,2,1]

list [1,2,3,2,1]
print(list)
print(list[::-1])
if list == list[::-1]:
    print("palindrom list")
else:
    print("not pallindrom list")    