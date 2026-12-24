import pandas as pd

# Завантаження даних з файлу
try:
    df = pd.read_csv("gdp_per_capita_2015_2024.csv")
    print("Файл успішно завантажено")
except FileNotFoundError:
    print("Помилка: файл не знайдено")
    exit()

# Базовий аналіз даних
print("\nПочаткові дані:")
print(df)

print("\nПерші 3 рядки DataFrame:")
print(df.head(3))

print("\nТипи даних:")
print(df.dtypes)

print("\nРозмір DataFrame:")
print(df.shape)

print("\nОписова статистика:")
print(df.describe())

# Перетворення типів даних
df["Year"] = pd.to_numeric(df["Year"], errors="coerce").astype("Int64")
df["GDP per capita (current US$)"] = pd.to_numeric(
    df["GDP per capita (current US$)"], errors="coerce"
)

print("\nТипи даних після оброблення:")
print(df.dtypes)

# Додавання розрахункового стовпця
year_avg = df.groupby("Year")["GDP per capita (current US$)"].transform("mean")
df["Diff_from_year_avg"] = (df["GDP per capita (current US$)"] - year_avg).round(2)

print("\nDataFrame з новим показником:")
print(df.head())

# Фільтрація даних за 2024 рік
filtered_df = df[
    (df["Year"] == 2024) & (df["GDP per capita (current US$)"] > 50000)
].copy()
print("\nРезультат фільтрації:")
print(filtered_df)

# Сортування за спаданням ВВП
sorted_df = df.sort_values(
    by="GDP per capita (current US$)", ascending=False
).copy()
print("\nРезультат сортування:")
print(sorted_df.head(10))

# Групування та агрегація за роками
grouped_df = (
    df.groupby("Year")["GDP per capita (current US$)"]
    .agg(["mean", "max", "min"])
    .round(2)
    .reset_index()
)
print("\nРезультат групування:")
print(grouped_df)

# Підрахунок унікальних значень
print("\nКількість унікальних країн та регіонів:", df["Country"].nunique())
print("Кількість унікальних років:", df["Year"].nunique())

# Збереження результатів у файли
df.to_csv("result_task1.csv", index=False, encoding="utf-8-sig")
grouped_df.to_csv("grouped_task1.csv", index=False, encoding="utf-8-sig")
print("\nРезультати збережено у result_task1.csv та grouped_task1.csv")