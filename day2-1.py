import nltk
import random
from nltk.corpus import names

def gender_features(word):
    return {'last letter': word[-1]}

labeled_names = (
    [(name, 'male') for name in names.words('male.txt')] +
    [(name, 'female') for name in names.words('female.txt')]
)

random.shuffle(labeled_names)

featuresets = [(gender_features(n), gender) for (n, gender) in labeled_names]

train_set, test_set = featuresets[5000:], featuresets[:2000]

classifier = nltk.NaiveBayesClassifier.train(train_set)

print(classifier.classify(gender_features('Sonika')))
print(nltk.classify.accuracy(classifier, test_set))
classifier.show_most_informative_features(10)