
# High frequency words from Obama's speech

import nltk
from nltk.corpus import inaugural

print("Obama 2009")
text_1 = inaugural.words(fileids='2009-Obama.txt')
print(text_1)

print("\nObama 2013")
text_2 = inaugural.words(fileids='2013-Obama.txt')
print(text_2)

print("\nF1")
f1 = nltk.FreqDist(text_1)
print(f1.most_common(5))

print("\nF2")
f2 = nltk.FreqDist(text_2)
print(f2.most_common(5))
