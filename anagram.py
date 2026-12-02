# Today's question: Check if two strings are anagrams.

# Inp : s1 = "Silent", s2 = "Listen"
# Out: True

# Inp : s1 = "Hey", s2 = "Hi"
# Out: False

x1 = input("Enter the 1st string: ")
x2 = input("Enter the 2nd string:")
c1={}
c2 ={}
for i in x1:
    if i  not in c1:
        c1[i] = 1
    else:
        c1[i] += 1
print(c1)
for i in x2:
    if i not in c2:
        c2[i] =1
    else:
        c2[1] +=1 
print(c2)
if c1 == c2 :
    print (True)
else:
    print(False)





