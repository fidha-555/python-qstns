# Question: Find the Most Frequently Occurring Word

# Write a Python program that takes a sentence as input and finds the word that appears the most number of times.

# Example:

# Input:

# sentence = "python is easy and python is powerful and python is popular python"

# Expected Output:

# Most frequent word: python
# Frequency: 3
sent= input("Enter the sentence:").lower().split()

count ={}
total = 0
for i in sent:
    if i not in count:
        count[i] = 1
    else:
        count[i] +=1
print(count)
max_count = 0
max_freq =0 
for i in count:
 if count[i] > max_count:
        max_count = count[i]
        max_freq = i
print(max_freq)
print(max_count)

  
