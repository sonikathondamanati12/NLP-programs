import nltk
nltk.data.path.append(r"D:\nltk_data")

from nltk.probability import ConditionalFreqDist
text1="Humans (Homo sapiens, meaning 'thinking man' or 'wise man', and collectively referred to as 'mankind' or 'humanity') are the most abundant and widespread species of primates, characterized by bipedalism, minimal body hair, and large, complex brains enabling the development of advanced technology, culture, and language. Humans are highly social beings and tend to live in complex social structures composed of many cooperating and competing groups, from families and kinship networks to political states. Social interactions between humans have established a wide variety of values, social norms, and rituals, which bolster human society. Curiosity and the human desire to understand and influence the environment have motivated humanity's development of art, science, philosophy, religion, mythology, and other fields of knowledge"

cfd=ConditionalFreqDist((len(word),word)for word in text1.split())
print(cfd[3])