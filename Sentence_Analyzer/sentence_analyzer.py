print("="*26)
print("   Sentence Analyzer")
print("="*26)

sentence = input("Enter a Sentence: ")
print("Total Characters: ",len(sentence))

words = sentence.split()
print("Total Words: ", len(words))

vowels = "aeiou"
count = 0
for character in sentence:
    if character in vowels:
        count += 1
print("Total Vowels: ", count)
print("Uppecase: ",sentence.upper())