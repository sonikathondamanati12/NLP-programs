
import nltk

text_1 = nltk.word_tokenize(open("president.text", encoding="utf-8").read().lower())

f1 = nltk.FreqDist(text_1)

f1

print("\nHigh frequency words\n")

for word, count in f1.most_common():
    print(word, ":", count)

print("\nTotal word count:", len(text_1))
