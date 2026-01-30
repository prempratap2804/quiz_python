n= input("enterr a sring:")
lower=upper=0
for ch in n:
    if ch.isupper():
        upper+=1
    elif ch.islower():
        lower+=1


print ("lower cases is",lower) 
print ("upper cases is",upper) 
 
         