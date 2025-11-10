text = []
list_of_words = []
dictionary_of_words = {}

while line := input():
    text.append(line)

for line in text:
    words = line.split()
    for word in words:

       for symbol in '.,:;"!?()\'':
           word = word.replace(symbol, '')
       list_of_words.append(word.lower())

for word in list_of_words:
    if word in dictionary_of_words:
        dictionary_of_words[word] += 1
    else:
        dictionary_of_words[word] = 1

sorted_words = sorted(dictionary_of_words, key=dictionary_of_words.get, reverse=True)
print(sorted_words)