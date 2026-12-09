# Find the first non-repeating character in a string
str = input("Enter the string:")
for i in range(len(str)):
    c=0
    for j in range(len(str)):
        if str[i] == str[j]:
            c = c+1
    if c == 1:
        print("First non_repeating character:",str[i])
        break
else:
    print("No non_repeating character")
    
