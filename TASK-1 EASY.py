# This program finds the top 3 most frequent words in a paragraph.
#Get input from the user
paragraph = input("Enter a paragraph:\n")

#Convert the paragraph to lowercase (to make counting easier)
paragraph = paragraph.lower()

#Remove punctuation (like .,!?)
punctuations = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''
for char in punctuations:
    paragraph = paragraph.replace(char, "")

#Split the paragraph into words
words = paragraph.split()

#Count how many times each word appears
word_count = {}
for word in words:
    if word in word_count:
        word_count[word] += 1
    else:
        word_count[word] = 1

#Sort the words by frequency (most to least)
sorted_words = sorted(word_count.items(), key=lambda item: item[1], reverse=True)

#Print the top 3 most frequent words
print("Top 3 most frequent words:")
for word, count in sorted_words[:3]:
    print(word, ":", count)
