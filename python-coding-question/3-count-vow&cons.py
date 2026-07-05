#Count vowels and consonants

word = "Pneumonoultramicroscopicsilicovolcanoconiosis"
word = "Mango"
vowels = "aeiou"
count_vowels = 0
count_consonants = 0
for ch in word:
    if ch.lower() in vowels:
        count_vowels += 1
    else:
        count_consonants += 1

print("Vowels: ", count_vowels)
print("Consonants: ", count_consonants)



# another way which check for alphabet only
text = input("Enter the word: ")

vowels = 0
consonants = 0

if text.isalpha():
    for ch in text.lower():
        if ch in "aeiou":
            vowels += 1
        else:
            consonants += 1

print(f"vowels: {vowels}")
print(f"consonants: {consonants}")


