def gender_features(word):
    return {'last letter':word[-1]}

gender_features('Obama')

from nltk.corpus import names
names.words()
print(len(names.words()))

labeled_names=([(name,'male') for name in names.words('male.txt')]+[(name,'female') for name in names.words('female.txt')])
print(labeled_names)