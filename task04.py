sentence = input('Enter a sentence')
sentence_by_words = sentence.split()
list_of_words = []
for word in sentence_by_words:
    for symbol in '.,:;"!?()\'':
        word = word.replace(symbol, '')
    list_of_words.append(word)
unique_words = list(set(list_of_words))
print(unique_words)