import string
import nltk
from nltk.corpus import gutenberg, stopwords
from nltk.probability import FreqDist
import matplotlib.pyplot as plt

# Завантаження потрібних даних
nltk.download("gutenberg", quiet=True)
nltk.download("stopwords", quiet=True)

# Завантаження тексту варіанта
text_file = "austen-emma.txt"
tokens = gutenberg.words(text_file)

# Видалення стоп-слів
stop_words = set(stopwords.words("english"))
without_stop_words = [word for word in tokens if word.lower() not in stop_words]

# Видалення пунктуації та зайвих символів
table = str.maketrans("", "", string.punctuation)
cleaned_words = [word.translate(table).lower() for word in without_stop_words]
cleaned_words = [word for word in cleaned_words if word.isalpha()]

print("Перші 20 слів після очищення:")
print(cleaned_words[:20])

# Підрахунок частоти слів
fdist = FreqDist(cleaned_words)
top_ten = fdist.most_common(10)

print(f"\n10 найбільш уживаних слів у тексті {text_file} після очищення:")
for i, (word, count) in enumerate(top_ten, start=1):
    print(f"{i}. {word} -> {count}")

# Побудова стовпчастої діаграми
labels = [word for word, _ in top_ten]
counts = [count for _, count in top_ten]
x_pos = range(len(labels))

plt.style.use("ggplot")
plt.figure(figsize=(10, 6))
bars = plt.bar(x_pos, counts, color="#55A868", edgecolor="black", linewidth=0.6)

offset = max(counts) * 0.015 if counts else 1
for bar, count in zip(bars, counts):
    plt.text(
        bar.get_x() + bar.get_width() / 2,
        bar.get_height() + offset,
        f"{count}",
        ha="center",
        va="bottom",
        fontsize=9
    )

plt.title(f"10 найбільш уживаних слів у тексті {text_file} після очищення")
plt.xlabel("Слово")
plt.ylabel("Кількість уживань")
plt.xticks(x_pos, labels, rotation=20, ha="right", fontsize=11)
if counts:
    plt.ylim(0, max(counts) * 1.12)
plt.tight_layout()
plt.savefig("task5_chart.png", dpi=150)
plt.show()