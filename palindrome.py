#Check if a string is Palindrome.
str = input("Enter a string:")
str = str.lower()
rev = ""
for i in str:
    rev = i+ rev
if str == rev:
    print("This string is palindrome")
else:
    print("Not palindrome")



