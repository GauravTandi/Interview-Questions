#Check the word is Palindrome or not 

word = "madam"

rev_s = ""

for ch in word:
    rev_s = ch + rev_s

if rev_s == word:
    print("yes")
else:
    print("no")
