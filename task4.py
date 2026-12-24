import nltk
from nltk.corpus import gutenberg
from nltk.probability import FreqDist
import matplotlib.pyplot as plt

# Завантаження архіву текстів
nltk.download("gutenberg", quiet=True)

# Завантаження тексту варіанта
text_file = "austen-emma.txt"
tokens = gutenberg.words(text_file)

# Підрахунок частоти елементів
fdist = FreqDist(tokens)
top_ten = fdist.most_common(10)

print(f"10 найбільш уживаних елементів у тексті {text_file}:")
for i, (word, count) in enumerate(top_ten, start=1):
    print(f"{i}. {repr(word)} -> {count}")

# Побудова стовпчастої діаграми
labels = [word for word, _ in top_ten]
counts = [count for _, count in top_ten]
x_pos = range(len(labels))

plt.style.use("ggplot")
plt.figure(figsize=(10, 6))
bars = plt.bar(x_pos, counts, color="#4C72B0", edgecolor="black", linewidth=0.6)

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

plt.title(f"10 найбільш уживаних елементів у тексті {text_file}")
plt.xlabel("Слово або символ")
plt.ylabel("Кількість уживань")
plt.xticks(x_pos, labels, fontsize=11)
if counts:
    plt.ylim(0, max(counts) * 1.12)
plt.tight_layout()
plt.savefig("task4_chart.png", dpi=150)
plt.show()