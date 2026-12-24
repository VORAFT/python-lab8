import pandas as pd
import matplotlib.pyplot as plt

# Завантаження даних з файлу
csv_file = "comptage_velo_2018.csv"
df = None
for enc in ("utf-8", "latin1"):
    for sep in (",", ";"):
        try:
            temp = pd.read_csv(csv_file, sep=sep, encoding=enc)
            if temp.shape[1] > 2:
                df = temp
                break
        except UnicodeDecodeError:
            continue
        except FileNotFoundError:
            print("Помилка: файл не знайдено")
            exit()
    if df is not None:
        break

if df is None:
    print("Помилка: не вдалося прочитати файл")
    exit()

# Перетворення дати та фільтрація за 2018 рік
date_col = next((col for col in df.columns if "date" in str(col).lower()), None)
if date_col is None:
    print("Помилка: стовпець з датою не знайдено")
    exit()

non_null_dates = df[date_col].dropna()
if non_null_dates.empty:
    print("Помилка: немає дат у файлі")
    exit()

sample_date = str(non_null_dates.iloc[0]).strip()
is_iso = len(sample_date) >= 10 and sample_date[4] == "-"
df[date_col] = pd.to_datetime(df[date_col], dayfirst=not is_iso, errors="coerce")
df = df.dropna(subset=[date_col])
df = df[df[date_col].dt.year == 2018].copy()

if df.empty:
    print("Помилка: немає даних за 2018 рік")
    exit()

# Відбір числових стовпців велодоріжок
ignored = ("unnamed", "heure", "time", "hour")
path_cols = []
for col in df.columns:
    if col == date_col or str(col).lower().startswith(ignored):
        continue
    numeric_col = pd.to_numeric(df[col], errors="coerce")
    if numeric_col.notna().any():
        df[col] = numeric_col
        path_cols.append(col)

df = df.set_index(date_col)[path_cols].sort_index()

# Первинний аналіз даних
print("Перші 5 рядків:")
print(df.head())

print("\nІнформація про DataFrame:")
df.info()

print("\nОписова статистика:")
print(df.describe())

# Загальна кількість велосипедистів за рік
total_by_path = df.sum()
print("\nЗагальна кількість велосипедистів за 2018 рік:")
print(int(total_by_path.sum()))

# Найпопулярніший місяць для трьох велодоріжок
month_names = {
    1: "Січень", 2: "Лютий", 3: "Березень", 4: "Квітень",
    5: "Травень", 6: "Червень", 7: "Липень", 8: "Серпень",
    9: "Вересень", 10: "Жовтень", 11: "Листопад", 12: "Грудень"
}

selected_paths = total_by_path.nlargest(min(3, len(path_cols))).index.tolist()
monthly_three = df[selected_paths].groupby(df.index.month).sum()

print("\nНайбільш популярний місяць для трьох велодоріжок:")
for path in selected_paths:
    best_month = int(monthly_three[path].idxmax())
    best_count = int(monthly_three[path].max())
    print(f"{path}: {month_names[best_month]} - {best_count}")

# Групування за місяцями та динаміка однієї велодоріжки
chosen_path = selected_paths[0]
monthly_series = df[chosen_path].groupby(df.index.month).sum()
diff_abs = monthly_series.diff()
diff_pct = (diff_abs / monthly_series.shift(1).replace(0, float("nan"))) * 100

dynamics_df = pd.DataFrame({
    "Місяць": [month_names[m] for m in monthly_series.index],
    "Кількість": monthly_series.values.astype(int),
    "Зміна": diff_abs.round(0),
    "Зміна %": diff_pct.round(1)
})

print(f"\nДинаміка використання велодоріжки {chosen_path}:")
print(dynamics_df.to_string(index=False))

# Побудова графіка за місяцями
plt.style.use("ggplot")
plt.rcParams["figure.figsize"] = (12, 6)

labels = [month_names[m] for m in monthly_series.index]
values = monthly_series.values

plt.figure()
plt.plot(labels, values, marker="o", linewidth=2, markersize=7, label=chosen_path)

max_val = max(values)
offset = max_val * 0.03 if max_val > 0 else 1
for i, val in enumerate(values):
    plt.text(i, val + offset, f"{int(val)}", ha="center", va="bottom", fontsize=9)

plt.title(f"Кількість велосипедистів на велодоріжці {chosen_path} за 2018 рік")
plt.xlabel("Місяць")
plt.ylabel("Кількість велосипедистів")
if max_val > 0:
    plt.ylim(0, max_val * 1.15)
plt.xticks(rotation=30, ha="right")
plt.legend()
plt.tight_layout()
plt.savefig("task2_chart.png", dpi=150)
plt.show()