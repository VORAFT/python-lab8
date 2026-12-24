import nltk
from nltk.corpus import gutenberg

# Завантаження архіву текстів
nltk.download("gutenberg", quiet=True)

# Виведення списку текстів та завантаження варіанта
print("Доступні тексти Project Gutenberg:")
print(gutenberg.fileids())

text_file = "austen-emma.txt"
tokens = gutenberg.words(text_file)

# Підрахунок усіх та унікальних токенів
total_tokens = len(tokens)
unique_tokens = len(set(tokens))

# Підрахунок лише слів без пунктуації
words = [word.lower() for word in tokens if word.isalpha()]
total_words = len(words)
unique_words = len(set(words))

# Порівняння отриманих значень
print(f"\nАналіз тексту {text_file}:")
print(f"Усі токени: {total_tokens}")
print(f"Унікальні токени: {unique_tokens}")
print(f"Частка унікальних токенів: {(unique_tokens / total_tokens) * 100:.2f}%")
print(f"Різниця між усіма та унікальними токенами: {total_tokens - unique_tokens}")

print(f"\nЛише слова без пунктуації: {total_words}")
print(f"Унікальні слова: {unique_words}")
print(f"Частка унікальних слів: {(unique_words / total_words) * 100:.2f}%")
print(f"Різниця між усіма та унікальними словами: {total_words - unique_words}")
print(f"Середня кількість повторень слова: {total_words / unique_words:.2f}")