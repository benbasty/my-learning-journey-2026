#string indexing
word = "python"
print(word[0])
print(word[3])
print(word[-1])
print(word[-2])

word = "Python"

print()
print(word[0:3])
print(word[2:5])
print(word[:4])
print(word[3:])
print(word[::-1])

letters = ["h", "e", "l", "l", "o"]
letters[0] = "H"
print()
print(letters)

word = "hello"
# word[0] = "H" #error
print()
print(word)

#instead we can construct a new string and perform operations on the previous word
new_word = "H" + word[1:]
print()
print(new_word)

#lowercase, uppercase normalization
words = ["Dance", "DANCE", "dance"]
normalized_words = []
for word in words:
    word = word.lower()
    normalized_words.append(word)
print()
print(normalized_words)

#whitespace normalization

text = "   Move   Connect\nLive\tFully   "
text_words = text.split() #turn the text into a list
normalized_text = " ".join(text_words) #combine the list into a string
print()
print(normalized_text)

#puntuation handling
text_dance = "Dance, dance! DANCE."
#using replace to remove the punctuation
text_dance = text_dance.replace(",", " ")
text_dance = text_dance.replace(".", " ")
text_dance = text_dance.replace("!", " ")
print()
print(text_dance.lower())

print()
print("A".isalnum())
print("7".isalnum())
print("!".isalnum())
print(" ".isalnum())

#vocabulary extraction
print()
energic_words = ["move", "connect", "move", "live"]

vocabulary=[]
for word in energic_words:
    if word not in vocabulary:
        vocabulary.append(word)
print(vocabulary)

#word frequency analysis
frequencies = {}
for word in energic_words:
    frequencies[word] = frequencies.get(word, 0) + 1
print()
print(frequencies)