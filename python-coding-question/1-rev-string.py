# reverse a string
word = "hello"

rev_s = ""

for ch in word:
    rev_s = ch + rev_s

print(rev_s)

# another way to do 
print(word[::-1], "using slicing")
