import string
import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.probability import FreqDist
from nltk.stem import WordNetLemmatizer

# Завантаження потрібних даних
nltk.download("gutenberg", quiet=True)
nltk.download("stopwords", quiet=True)
nltk.download("wordnet", quiet=True)
nltk.download("omw-1.4", quiet=True)

# Завантаження тексту варіанта
text_file = "austen-emma.txt"
tokens = gutenberg.words(text_file)

# Видалення стоп-слів і пунктуації
stop_words = set(stopwords.words("english"))
table = str.maketrans("", "", string.punctuation)

cleaned_words = [
    word.translate(table).lower()
    for word in tokens
    if word.lower() not in stop_words
]
cleaned_words = [word for word in cleaned_words if word.isalpha()]

# Лематизація слів
lemmatizer = WordNetLemmatizer()
lemmatized_words = [lemmatizer.lemmatize(word) for word in cleaned_words]

# Виведення прикладів лематизації
print("Приклади слів після лематизації:")
seen = set()
count_examples = 0
for orig, lemma in zip(cleaned_words, lemmatized_words):
    if orig != lemma and orig not in seen:
        print(f"{orig} -> {lemma}")
        seen.add(orig)
        count_examples += 1
        if count_examples == 10:
            break

# Підрахунок частоти слів
fdist = FreqDist(lemmatized_words)
top_ten = fdist.most_common(10)

print(f"\n10 найбільш уживаних слів у тексті {text_file} після лематизації:")
for i, (word, count) in enumerate(top_ten, start=1):
    print(f"{i}. {word} -> {count}")